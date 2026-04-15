# Model Explanations

This file explains why each model was trained with the settings that were used, what those settings produced, and why the result was good or weak.

## Experiment Flowchart

```mermaid
flowchart TD
	A[Dataset and local training setup] --> B[Raw baselines]
	B --> C[EXP_01: YOLOv8s raw]
	B --> D[EXP_04: YOLOv5 raw]

	A --> E[Preprocessing tests]
	E --> F[EXP_02: YOLOv8s + CLAHE]
	E --> G[EXP_05: YOLOv5 + CLAHE]

	F --> H[Stage 1 hyperparameter search]
	H --> I[EXP_02A: s1_01]
	H --> J[EXP_02B: s1_02]
	H --> K[EXP_02C: s1_03]
	H --> L[EXP_02D: s1_04]
	H --> M[EXP_02E: s1_017 best search run]
	M --> N[EXP_02F: final CLAHE tuned run]

	C --> O[Resolution and stability tuning]
	D --> O
	O --> P[EXP_03: YOLOv8s fixed-size larger-image run]

	A --> Q[Newer model family]
	Q --> R[EXP_07: YOLO11s final run]
	Q --> S[EXP_08: smaller YOLO11 variant]
	Q --> T[EXP_09: YOLO11m parallel run]

	N --> U[Final comparison]
	P --> U
	R --> U
	S --> U
	T --> U

	U --> V[Best overall balance: YOLO11 family]
	U --> W[Main remaining weakness: low mAP50_95 vs mAP50]
```

## EXP_01_yolov8 - Raw Yolov8s baseline

Why these settings were used:
- `Yolov8s` was used as a lightweight baseline.
- `640` image size was the default balance between detail and speed.
- `100` epochs and `patience=20` gave the model enough time to stabilize.
- `batch=16` was a practical batch size for the available hardware.
- `save=True` and `plots=True` were used to capture training curves and outputs.

What it yielded:
- `mAP50=0.7293`
- `mAP50_95=0.4137`
- `precision=0.807`
- `recall=0.6401`

Why it was good or weak:
- It was a strong baseline and gave the best simple starting point.
- The main weakness was that `mAP50_95` was much lower than `mAP50`, which means the boxes were not as tight as they could be.
- It was not tuned beyond the default-style setup, so it left performance on the table.

## EXP_02_yolov8_clahe_base - CLAHE with YOLOv8s

Why these settings were used:
- `yolov8s` was chosen to test whether a slightly larger model would benefit from CLAHE.
- `CLAHE` was used to improve contrast in underwater images.
- `50` epochs was enough for a baseline comparison without overcommitting compute.
- `640` image size and `batch=16` kept the run comparable to the raw baseline.

What it yielded:
- `mAP50=0.70894`
- `mAP50_95=0.39845`
- `precision=0.75122`
- `recall=0.64618`

Why it was good or weak:
- CLAHE did not clearly improve detection here.
- The larger model did not convert the extra capacity into better localization.
- This suggests the enhancement helped contrast, but not enough to overcome the dataset difficulty.

## EXP_02A_yolov8_clahe_s1_01 - Stage 1 search

Why these settings were used:
- `epochs=20` and `fraction=0.6` were used for fast hyperparameter search.
- `imgsz=512` reduced compute cost during the search stage.
- `mosaic=1.0`, `mixup=0.0`, `hsv_s=0.7`, and `hsv_v=0.4` were chosen to test stronger augmentation for underwater variability.
- `lr0`, `lrf`, `weight_decay`, and `warmup_epochs` were sampled because those usually control convergence behavior the most.

What it yielded:
- `mAP50=0.32823`
- `mAP50_95=0.24348`
- `precision=0.37067`
- `recall=0.31598`

Why it was good or weak:
- It was intentionally a search run, so the low score is not surprising.
- Using only 60% of the data and only 20 epochs made it too shallow to judge final quality.
- The model likely underfit and the strong augmentation may have made small objects harder to learn.

## EXP_02B_yolov8_clahe_s1_02 - Stage 1 search

Why these settings were used:
- Same stage-1 search strategy as the previous run, but with a different sampled learning configuration.
- The goal was to compare convergence under the same data and augmentation budget.

What it yielded:
- `mAP50=0.32979`
- `mAP50_95=0.24444`
- `precision=0.37976`
- `recall=0.34336`

Why it was good or weak:
- It was slightly better than the first search run, but still far from usable as a final model.
- The result suggests the sampled learning rates were not enough to rescue the small-image search setup.
- It remained a screening run rather than a final training configuration.

## EXP_02C_yolov8_clahe_s1_03 - Stage 1 search

Why these settings were used:
- Same search recipe, with another sampled hyperparameter set.
- The purpose was to see whether the search space had a better basin.

What it yielded:
- `mAP50=0.32318`
- `mAP50_95=0.24206`
- `precision=0.32009`
- `recall=0.34596`

Why it was good or weak:
- This run was weaker on precision, so it produced more false positives.
- That usually means the sampled parameters pushed the model toward overly loose detection.
- It confirmed that the stage-1 search needed refinement before final training.

## EXP_02D_yolov8_clahe_s1_04 - Stage 1 search

Why these settings were used:
- Another sampled stage-1 run under the same search budget.
- Kept the same augmentation and partial-data design for fair comparison.

What it yielded:
- `mAP50=0.3195`
- `mAP50_95=0.23201`
- `precision=0.38002`
- `recall=0.29751`

Why it was good or weak:
- Recall dropped, which means the model missed more objects.
- That is a bad sign for underwater detection, where objects are already hard to see.
- The search settings were useful for exploration, but not strong enough for final use.

## EXP_02E_yolov8_clahe_s1_017 - Best CLAHE search run

Why these settings were used:
- This was one of the stage-1 search candidates that performed best.
- It kept the same fast-search setup to identify the strongest configuration before full training.

What it yielded:
- `mAP50=0.34453`
- `mAP50_95=0.24968`
- `precision=0.36315`
- `recall=0.34453`

Why it was good or weak:
- It was the best of the short CLAHE search runs, but still far below the main baselines.
- The low localization score shows the search stage still had not found a stable final configuration.
- This run was useful as a selector, not as a final detector.

## EXP_02F_yolov8_clahe_100ep - Final CLAHE tuned run

Why these settings were used:
- `100` epochs and `fraction=1.0` were used for a full final training pass.
- `imgsz=640` restored the higher resolution needed for smaller objects.
- The best sampled `lr0`, `lrf`, `weight_decay`, and `warmup_epochs` were carried forward from search.
- `mosaic`, `mixup`, `hsv_s`, `hsv_v`, and `close_mosaic` came from the best configuration because augmentation and color shifts mattered for underwater data.

What it yielded:
- `mAP50=0.35795`
- `mAP50_95=0.26149`
- `precision=0.36642`
- `recall=0.37334`

Why it was good or weak:
- It improved over the stage-1 search runs, so the tuning helped.
- Even so, the final score stayed modest, which suggests the model still struggled with the dataset.
- The likely issue is that the combination of small-object detection and heavy augmentation did not translate into strong box precision.

## EXP_04_yolov5_raw - YOLOv5 baseline

Why these settings were used:
- `yolov5s` was used as a classic baseline to compare against YOLOv8.
- `50` epochs and `640` image size matched the other baseline style runs.
- The run was kept simple so the architecture comparison would be fair.

What it yielded:
- `mAP50=0.71381`
- `mAP50_95=0.38449`
- `precision=0.78996`
- `recall=0.64379`

Why it was good or weak:
- It performed reasonably well, but did not beat the best YOLOv8 baseline.
- The lower `mAP50_95` shows that localization quality was still limited.
- It was a solid comparison model, but not the strongest overall choice.

## EXP_05_yolov5_clahe - YOLOv5 with CLAHE

Why these settings were used:
- CLAHE was paired with YOLOv5 to test whether contrast enhancement helped an older baseline too.
- The rest of the settings stayed close to the raw YOLOv5 run for fair comparison.

What it yielded:
- `mAP50=0.7081`
- `mAP50_95=0.38209`
- `precision=0.76203`
- `recall=0.64553`

Why it was good or weak:
- CLAHE again did not produce a real gain.
- The performance was slightly below the raw YOLOv5 run, so the preprocessing was not enough to help.
- This suggests the contrast change alone was not solving the core detection problem.

## EXP_03_yolov8_fixed_run - YOLOv8s fixed-size larger-image run

Why these settings were used:
- `yolov8s` gave more capacity than `Yolov8s`.
- `800` image size was used to preserve more detail for small underwater objects.
- `lr0=0.0035`, `lrf=0.12`, `weight_decay=0.0005`, and `warmup_epochs=3.0` were chosen as a conservative, stable training schedule.
- `mosaic=0.35` reduced overly aggressive compositing, which can hurt tiny-object recognition.
- `cos_lr=True` was used to make the learning rate decay smoother.

What it yielded:
- `mAP50=0.39999`
- `mAP50_95=0.29754`
- `precision=0.41832`
- `recall=0.41999`

Why it was good or weak:
- The larger image size should help small objects, and it did improve over the stage-1 search runs.
- But the final localization score was still low, so the model was not fully stable.
- This looks like a decent configuration idea, but it still underdelivered relative to the compute cost.

## EXP_07_yolo11s_run - YOLO11s final run

Why these settings were used:
- `yolo11s` was used to test a newer model family with stronger detection behavior.
- `800` image size kept the small-object detail high.
- `150` epochs gave the model enough room to converge.
- `amp=False` suggests the run was kept conservative for stability.
- The same small-object-friendly settings were preserved: `weight_decay=0.0005`, `warmup_epochs=3.0`, `mosaic=0.35`, `mixup=0.0`, `close_mosaic=15`, `hsv_s=0.6`, `hsv_v=0.3`, `cos_lr=True`.

What it yielded:
- `mAP50=0.74441`
- `mAP50_95=0.43249`
- `precision=0.80413`
- `recall=0.66253`

Why it was good or weak:
- This is one of the strongest runs in the set.
- It improved both detection quality and box quality compared with the older YOLOv8 and YOLOv5 baselines.
- The remaining weakness is that `mAP50_95` is still much lower than `mAP50`, so the model is good at finding objects but not always perfect at tight localization.

## EXP_08_yolo_v11_small - Smaller YOLO11 variant

Why these settings were used:
- This model was used to test a smaller YOLO11 configuration against the larger one.
- The same training recipe was kept so the comparison would reflect model capacity rather than training noise.

What it yielded:
- `mAP50=0.72`
- `mAP50_95=0.4`
- `precision=0.76`
- `recall=0.65`

Why it was good or weak:
- The result is respectable, but it does not stand out from the stronger runs.
- The smaller model likely lacked the capacity to match the best box precision.
- It is useful if efficiency matters, but not if the goal is maximum accuracy.

## EXP_09_yolo11m_parallel - YOLO11m parallel run

Why these settings were used:
- `yolo11m` was used to test a larger-capacity model in the same family.
- The run appears to have been trained in parallel, likely to speed experimentation.
- The same small-object-friendly settings were reused for consistency.

What it yielded:
- `mAP50=0.74691`
- `mAP50_95=0.42557`
- `precision=0.76964`
- `recall=0.76964`

Why it was good or weak:
- This run gave the highest `mAP50` in the set, which means it found objects very well.
- The box-quality score was still slightly below the best YOLO11s run, so the larger model did not fully win on localization.
- The result is strong, but it may not justify the extra model size if speed matters.

## Overall pattern

What the experiments show:
- Plain baselines were solid, but not enough for perfect localization.
- CLAHE did not meaningfully improve results on its own.
- Stage-1 hyperparameter search was necessary, but the partial-data short runs were too weak to be final answers.
- Larger image sizes helped small-object visibility.
- The newer YOLO11 family gave the best overall balance.
- The biggest remaining weakness across the project is that `mAP50_95` stays noticeably below `mAP50`, which means box precision is still the main limitation.

If you want, I can turn this into a cleaner report table next, with one row per model and columns for `why`, `result`, and `weakness`.
