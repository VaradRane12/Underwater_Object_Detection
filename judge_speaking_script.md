# Judge Presentation Speaking Script

Use this script with the images in the folder `judge_presentation_assets`, in order from 01 to 09.

## Slide 1 - 01_models_compared.png
"Good [morning/afternoon], and thank you for your time.
This project compares underwater object detection performance across YOLOv5, YOLOv8, and YOLO11 model families.
I evaluated raw training, CLAHE preprocessing, and hyperparameter-tuned configurations to find what actually improves results.
The goal was not just to detect objects, but to improve localization quality as well."

## Slide 2 - 02_overall_ranking_map50.png
"This chart ranks all experiments by mAP50, which reflects object-finding performance.
The first clear outcome is that YOLO11-based runs are at the top overall.
So if we focus only on object detection success, the newer architecture gives a measurable advantage.
This helped us identify the strongest candidates early."

## Slide 3 - 03_overall_ranking_map50_95.png
"Now we apply a stricter metric, mAP50-95, which better captures bounding-box quality.
Scores drop compared to mAP50, and that gap is important.
It shows that for this underwater dataset, finding objects is easier than tightly localizing them.
So localization became the main technical challenge across most models."

## Slide 4 - 04_preprocessing_impact.png
"Here we isolate preprocessing impact.
CLAHE was included because underwater data often suffers from low contrast and haze.
However, the comparison shows CLAHE alone did not create a major performance jump.
So visibility enhancement helped in some cases, but it was not the primary driver of model quality."

## Slide 5 - 05_hyper_tuned_vs_not.png
"This slide compares hyperparameter-tuned runs versus non-tuned runs.
Tuning gave more consistent gains than preprocessing alone.
The most influential settings were learning rate, weight decay, warmup behavior, and augmentation strength.
This confirmed that optimization strategy matters more than just applying one image-enhancement method."

## Slide 6 - 06_clahe_stage_vs_final.png
"This is the CLAHE workflow breakdown.
Stage-1 search runs were intentionally short and exploratory, so they were weaker.
After selecting stronger settings and running a full final training pass, performance improved.
So the pipeline worked as intended: search for promising settings first, then commit compute to final training."

## Slide 7 - 07_precision_recall_tradeoff.png
"This scatter plot shows precision-recall tradeoffs per experiment.
Better models maintain both high precision and high recall, instead of improving one while sacrificing the other.
In practical terms, that means fewer false alarms and fewer missed objects.
This view validates why we evaluated multiple metrics instead of relying on one score."

## Slide 8 - 08_epoch_vs_performance.png
"This chart addresses a common question: does training longer always help?
The answer here is no.
Higher epoch counts only helped when model choice and hyperparameters were already strong.
So architecture and tuning quality had more impact than simply increasing training duration."

## Slide 9 - 09_hyperparameter_correlation.png
"This correlation view summarizes how key numeric settings moved with performance.
There is no single magic hyperparameter that explains all gains.
The best results came from balanced settings across learning schedule and augmentation.
This supports the final conclusion that robust performance requires combined tuning, not one aggressive parameter change."

## Closing (after final image)
"To conclude:
YOLO11 models delivered the strongest overall results on this underwater detection task.
CLAHE alone was not enough, but structured hyperparameter tuning improved outcomes.
The main remaining challenge is reducing the gap between detection success and localization strictness.
Our next step would be targeted localization-focused tuning and data refinement for small-object box quality."

## Optional 20-second backup close
"In one line: newer YOLO11 architecture plus careful tuning outperformed baseline and preprocessing-only approaches, but localization precision remains the key optimization target."