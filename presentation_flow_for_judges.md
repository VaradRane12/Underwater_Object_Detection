# Presentation Flow for Judges

Use the images in [judge_presentation_assets](judge_presentation_assets) in exact numeric order.

## 1. Setup the comparison
Image: [judge_presentation_assets/01_models_compared.png](judge_presentation_assets/01_models_compared.png)

Talking points:
- We compared YOLOv5, YOLOv8, and YOLO11 families on the same underwater detection task.
- We evaluated both detection quality and localization quality.
- This gives a fair model-family baseline before discussing tuning.

## 2. Show best object-finding performance
Image: [judge_presentation_assets/02_overall_ranking_map50.png](judge_presentation_assets/02_overall_ranking_map50.png)

Talking points:
- This is ranking by mAP50, which measures object detection success.
- YOLO11 models rise to the top in this metric.
- This establishes the strongest candidates quickly.

## 3. Show stricter localization quality
Image: [judge_presentation_assets/03_overall_ranking_map50_95.png](judge_presentation_assets/03_overall_ranking_map50_95.png)

Talking points:
- This is ranking by mAP50-95, which is stricter and checks box quality.
- Scores are lower than mAP50, showing localization is harder than object finding.
- This is the key weakness across most runs.

## 4. Is preprocessing enough?
Image: [judge_presentation_assets/04_preprocessing_impact.png](judge_presentation_assets/04_preprocessing_impact.png)

Talking points:
- We tested CLAHE to improve underwater contrast.
- CLAHE alone did not give a major jump.
- So preprocessing helps visibility but is not the main performance driver.

## 5. Does tuning help?
Image: [judge_presentation_assets/05_hyper_tuned_vs_not.png](judge_presentation_assets/05_hyper_tuned_vs_not.png)

Talking points:
- Hyperparameter tuning was compared directly against non-tuned runs.
- Tuning generally improves outcomes over naive settings.
- Important tuning knobs were lr, weight decay, warmup, and augmentation strength.

## 6. CLAHE workflow proof
Image: [judge_presentation_assets/06_clahe_stage_vs_final.png](judge_presentation_assets/06_clahe_stage_vs_final.png)

Talking points:
- Stage-1 search runs were intentionally short and weaker.
- Final CLAHE run improves over stage search, proving tuning value.
- But even optimized CLAHE does not dominate the best YOLO11 runs.

## 7. Precision-recall behavior
Image: [judge_presentation_assets/07_precision_recall_tradeoff.png](judge_presentation_assets/07_precision_recall_tradeoff.png)

Talking points:
- This plot shows tradeoff between false positives and missed detections.
- Stronger runs balance both precision and recall, not just one metric.
- It validates why we did not rely on only one score.

## 8. Training length effect
Image: [judge_presentation_assets/08_epoch_vs_performance.png](judge_presentation_assets/08_epoch_vs_performance.png)

Talking points:
- More epochs alone did not guarantee best performance.
- Architecture and tuning quality mattered more than training longer.
- This justifies focusing on model+tuning strategy, not only epoch count.

## 9. Hyperparameter interpretation
Image: [judge_presentation_assets/09_hyperparameter_correlation.png](judge_presentation_assets/09_hyperparameter_correlation.png)

Talking points:
- This summarizes how numeric settings move with performance.
- No single hyperparameter explains everything.
- Best results came from a balanced configuration, not one aggressive setting.

## 10. Final close (no new chart needed)
Talking points:
- Best overall family: YOLO11.
- Main unresolved issue: localization gap (mAP50 vs mAP50-95).
- Practical conclusion: model family and tuning had stronger impact than preprocessing alone.
