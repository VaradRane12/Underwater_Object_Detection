import argparse
import importlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


DEFAULT_CLASS_NAMES = [
    "holothurian",
    "echinus",
    "scallop",
    "starfish",
    "fish",
    "corals",
    "diver",
    "cuttlefish",
    "turtle",
    "jellyfish",
]




def ensure_package(import_name: str, pip_name: str) -> None:
    try:
        importlib.import_module(import_name)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pip_name])




def build_data_yaml(dataset_root: Path, yaml_path: Path, class_names: list[str]) -> None:
    dataset_root = dataset_root.resolve()
    yaml_text = "\n".join(
        [
            f"path: {dataset_root}",
            "train: train/images",
            "val: val/images",
            "test: test/images",
            "",
            f"nc: {len(class_names)}",
            f"names: {class_names}",
        ]
    )
    yaml_path.parent.mkdir(parents=True, exist_ok=True)
    yaml_path.write_text(yaml_text + "\n", encoding="utf-8")




def validate_dataset_layout(dataset_root: Path) -> None:
    required_dirs = [
        dataset_root / "train" / "images",
        dataset_root / "val" / "images",
        dataset_root / "test" / "images",
    ]
    missing = [str(p) for p in required_dirs if not p.exists()]
    if missing:
        raise FileNotFoundError("Missing dataset folders:\n" + "\n".join(missing))


    for split in ["train", "val", "test"]:
        split_dir = dataset_root / split / "images"
        count = len(list(split_dir.glob("*.jpg"))) + len(list(split_dir.glob("*.png")))
        print(f"{split_dir}: {count} image files")




def resolve_dataset_root(dataset_arg: str) -> Path:
    raw = Path(dataset_arg)
    candidates = [
        raw,
        Path.cwd() / raw,
        Path(__file__).resolve().parent / raw,
        Path.home() / "Downloads" / "archive" / "enhanced_dataset",
    ]


    checked: list[Path] = []
    for candidate in candidates:
        resolved = candidate.resolve()
        if resolved in checked:
            continue
        checked.append(resolved)
        if (resolved / "train" / "images").exists() and (resolved / "val" / "images").exists() and (resolved / "test" / "images").exists():
            return resolved


    checked_text = "\n".join(str(p) for p in checked)
    raise FileNotFoundError(
        "Could not find a valid dataset root. Checked:\n"
        + checked_text
        + "\n\nExpected folders:\n"
        + "train/images\nval/images\ntest/images\n\n"
        + "Pass an explicit path with --dataset-root if your dataset is elsewhere."
    )




def resolve_model_source(model_arg: str) -> str:
    model_path = Path(model_arg)


    # If user provided an explicit local path, it must exist.
    if model_path.exists():
        return str(model_path)
    if model_path.parent != Path("."):
        raise FileNotFoundError(f"Model file was not found: {model_path}")


    # For built-in YOLO weights names, download them if missing.
    if model_path.suffix == ".pt" and (
        model_path.name.startswith("yolov8") or model_path.name.startswith("yolo11")
    ):
        target = Path.cwd() / model_path.name
        if target.exists():
            return str(target)


        release_tags = ["v8.4.0", "v8.3.0", "v8.2.0"]
        last_error: Exception | None = None
        for tag in release_tags:
            url = f"https://github.com/ultralytics/assets/releases/download/{tag}/{model_path.name}"
            for attempt in range(1, 4):
                try:
                    print(f"Downloading model weights ({attempt}/3): {url}")
                    urllib.request.urlretrieve(url, target)
                    return str(target)
                except Exception as exc:  # pragma: no cover - network/runtime dependent
                    last_error = exc
                    time.sleep(2)


        raise RuntimeError(
            f"Failed to download {model_path.name} after multiple attempts. "
            "Check internet access or pass a local model path with --model."
        ) from last_error


    # Keep non-file model inputs unchanged for Ultralytics handling.
    return model_arg




def main() -> None:
    parser = argparse.ArgumentParser(description="YOLOv8 optimized trainer (stable for small underwater objects)")
    parser.add_argument("--dataset-root", type=str,
                        default="enhanced_dataset")
    parser.add_argument("--yaml-path", type=str, default="data_enhanced.yaml")
    parser.add_argument("--project", type=str, default="results")


    # FIXED CORE CHANGES
    parser.add_argument("--model", type=str, default="/workspace/yolov8s.pt")   # upgraded model
    parser.add_argument("--imgsz", type=int, default=800)            # higher resolution
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--device", type=str, default="0")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--patience", type=int, default=20)
    parser.add_argument("--workers", type=int, default=2)


    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--split", type=str, default="test", choices=["train", "val", "test"])


    args, unknown = parser.parse_known_args()


    ensure_package("pandas", "pandas")
    ensure_package("ultralytics", "ultralytics")


    import pandas as pd
    import torch
    from ultralytics import YOLO


    dataset_root = resolve_dataset_root(args.dataset_root)
    yaml_path = Path(args.yaml_path)
    project_path = Path(args.project)
    project_path.mkdir(parents=True, exist_ok=True)


    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA build: {torch.version.cuda}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA device: {torch.cuda.get_device_name(0)}")


    print("\nValidating dataset...")
    validate_dataset_layout(dataset_root)


    print(f"\nWriting yaml to: {yaml_path}")
    build_data_yaml(dataset_root, yaml_path, DEFAULT_CLASS_NAMES)


    print("\nStarting training with stable config...")


    model_source = resolve_model_source(args.model)
    model = YOLO(model_source)
    run_name = f"{Path(model_source).stem}_run"


    model.train(
        data=str(yaml_path),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        amp=False,
        seed=args.seed,
        deterministic=True,
        project=str(project_path),
        name=run_name,
        exist_ok=True,
        patience=args.patience,
        workers=args.workers,


        # FIXED HYPERPARAMETERS (stable setup)
        lr0=0.0035,
        lrf=0.12,
        weight_decay=0.0005,
        warmup_epochs=3.0,


        mosaic=0.35,
        mixup=0.0,
        close_mosaic=15,


        hsv_s=0.6,
        hsv_v=0.3,


        cos_lr=True
    )


    print("\nRunning evaluation...")


    metrics = model.val(
        data=str(yaml_path),
        split=args.split,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        verbose=False,
    )


    results = {
        "mAP50-95": float(metrics.box.map),
        "mAP50": float(metrics.box.map50),
        "precision": float(metrics.box.mp),
        "recall": float(metrics.box.mr),
        "weights": str(project_path / run_name / "weights" / "best.pt"),
    }


    df = pd.DataFrame([results])
    out_csv = project_path / "final_results.csv"
    out_json = project_path / "final_config.json"


    df.to_csv(out_csv, index=False)
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")


    print("\nFinal Results:")
    print(df.to_string(index=False))
    print(f"\nSaved: {out_csv}")
    print(f"Saved: {out_json}")




if __name__ == "__main__":
    main()




