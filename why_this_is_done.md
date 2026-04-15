# Why This Is Done

This file explains why the project data was reorganized and why the training settings are stored the way they are.

## 1. Why the JSON was updated

The `model_training_full_settings.json` file was rewritten so the saved paths point to this laptop's workspace instead of the original Windows/Kaggle paths.

Why this matters:
- The file becomes usable on the current machine.
- Notebook paths and result folders can be opened directly from the local workspace.
- The same experiment history is preserved, but it now matches the environment you are working in.

## 2. Why the CSV was reorganized

The `final_results - final_results.csv` file was reordered so the important experiment information appears first and the long path fields appear at the end.

Why this matters:
- It is easier to scan the table without reading long file paths first.
- The most important parts of each experiment are visible immediately: model, preprocessing, score, epoch, and notes.
- The file still keeps all of the artifact paths, but they are moved out of the way.

## 3. Why the hyperparameters were added as columns

The CSV now includes separate columns for hyperparameters and training settings such as:
- `epochs`
- `imgsz`
- `batch`
- `device`
- `seed`
- `patience`
- `workers`
- `amp`
- `optimizer`
- `cos_lr`
- `close_mosaic`
- `mosaic`
- `mixup`
- `hsv_s`
- `hsv_v`
- `lr0`
- `lrf`
- `weight_decay`
- `warmup_epochs`

Why this matters:
- Hyperparameters are part of the experiment record, not just a comment.
- Separate columns make it easier to sort, filter, compare, and analyze experiments.
- You can see which settings likely affected the performance numbers.
- The data becomes more useful for later reporting, plots, or spreadsheet analysis.

## 4. Why the settings text is still kept

The original `TRAINING_SETTINGS` text is still present even though the individual values are now split out.

Why this matters:
- It preserves the full original context.
- You can still read the settings exactly as they were recorded.
- The structured columns and the raw text together give both readability and traceability.

## 5. Why the paths are at the end

The file and artifact paths are kept at the end of the CSV.

Why this matters:
- Paths are useful, but they are not the first thing you usually want to inspect.
- Keeping them last makes the table cleaner.
- It reduces visual clutter when comparing runs.

## 6. Why this structure is useful

The final layout is designed for two purposes at once:
- human reading
- later analysis

It gives you a concise summary at the front, full parameter detail in the middle, and traceable file locations at the end.
