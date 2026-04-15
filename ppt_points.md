# PPT Points and Images to Add

## Slide 1: Title
- Project title: underwater object detection comparison across YOLO models.
- Mention that the work compares raw, CLAHE, tuned, and larger-model runs.
- Add a simple title image or one best result image if you want a visual opener.

## Slide 2: What Was Compared
- Compared YOLOv5, YOLOv8, YOLO11, and YOLOv11 variants.
- Compared raw vs CLAHE preprocessing.
- Compared baseline runs vs hyperparameter-tuned runs.
- Goal was to find the best balance between detection quality and localization quality.

Suggested image:
- [analysis_graphs/02_model_family_comparison_readable.png](analysis_graphs/02_model_family_comparison_readable.png)

## Slide 3: Overall Performance Ranking
- Show which experiments achieved the best mAP50.
- Show which experiments achieved the best mAP50-95.
- Explain that mAP50 shows object finding performance, while mAP50-95 is stricter and shows box quality.
- Point out the gap between mAP50 and mAP50-95 as the main limitation in weaker models.

Suggested images:
- [analysis_graphs/01a_overall_ranking_map50.png](analysis_graphs/01a_overall_ranking_map50.png)
- [analysis_graphs/01b_overall_ranking_map50_95.png](analysis_graphs/01b_overall_ranking_map50_95.png)

## Slide 4: Model Family Comparison
- YOLO11 models generally performed better than YOLOv5 and most YOLOv8 runs.
- Larger model capacity helped, but not every larger model automatically won.
- Efficiency and accuracy were not identical: some smaller models were still competitive.

Suggested image:
- [analysis_graphs/02_model_family_comparison_readable.png](analysis_graphs/02_model_family_comparison_readable.png)

## Slide 5: Preprocessing Effect
- CLAHE was tested to improve underwater contrast.
- The graphs show CLAHE did not guarantee a big gain by itself.
- This suggests preprocessing helps visibility, but model design and training settings still matter more.

Suggested image:
- [analysis_graphs/03_preprocessing_impact_readable.png](analysis_graphs/03_preprocessing_impact_readable.png)

## Slide 6: Hyperparameter Tuning Effect
- Stage-1 search runs were used to explore learning rate, weight decay, warmup, and augmentation settings.
- Tuning improved the final CLAHE run compared with the short search runs.
- The tuned runs still showed that small-object detection is hard and needs careful balance.

Suggested images:
- [analysis_graphs/04_hyper_tuned_vs_not_readable.png](analysis_graphs/04_hyper_tuned_vs_not_readable.png)
- [analysis_graphs/08_clahe_stage_vs_final_readable.png](analysis_graphs/08_clahe_stage_vs_final_readable.png)

## Slide 7: Precision vs Recall
- Precision shows how many predicted objects were correct.
- Recall shows how many real objects the model found.
- Strong models balance both instead of over-predicting or missing objects.
- The scatter plot helps explain the tradeoff between false positives and missed detections.

Suggested image:
- [analysis_graphs/05_precision_recall_scatter_readable.png](analysis_graphs/05_precision_recall_scatter_readable.png)

## Slide 8: Epoch and Training Behavior
- More epochs helped some runs, but training length alone did not solve the problem.
- The trend shows that architecture and hyperparameters matter more than just training longer.
- Useful for explaining why the 100-epoch and 150-epoch final runs were included.

Suggested image:
- [analysis_graphs/06_epoch_vs_performance_readable.png](analysis_graphs/06_epoch_vs_performance_readable.png)

## Slide 9: Hyperparameter Correlation
- This chart connects numeric hyperparameters with performance metrics.
- Learning rate, weight decay, mosaic, and warmup settings are the main knobs to mention.
- Use this slide to explain that the final scores came from a combination of settings, not one magic value.

Suggested image:
- [analysis_graphs/07_hyperparameter_correlation_heatmap_readable.png](analysis_graphs/07_hyperparameter_correlation_heatmap_readable.png)

## Slide 10: Best Results Summary
- Best overall performance came from the newer YOLO11 runs.
- YOLO11m had the best mAP50 in the set.
- YOLO11s gave very strong overall balance and better localization than most others.
- The biggest remaining weakness across the project was the gap between mAP50 and mAP50-95.

Suggested image:
- [analysis_graphs/01a_overall_ranking_map50.png](analysis_graphs/01a_overall_ranking_map50.png)
- [analysis_graphs/01b_overall_ranking_map50_95.png](analysis_graphs/01b_overall_ranking_map50_95.png)

## Slide 11: Final Takeaway
- Raw baselines were decent but not enough for best localization.
- CLAHE alone was not a major fix.
- Hyperparameter tuning helped, but the strongest improvement came from newer YOLO11 models.
- Final conclusion: model choice and tuning mattered more than preprocessing alone.

Suggested image:
- [analysis_graphs/02_model_family_comparison_readable.png](analysis_graphs/02_model_family_comparison_readable.png)

## Short presentation flow
- Problem and dataset
- Models compared
- Overall ranking
- Preprocessing effect
- Hyperparameter tuning effect
- Precision/recall behavior
- Best model and conclusion

## Best images to keep in the deck
- [analysis_graphs/01a_overall_ranking_map50.png](analysis_graphs/01a_overall_ranking_map50.png)
- [analysis_graphs/01b_overall_ranking_map50_95.png](analysis_graphs/01b_overall_ranking_map50_95.png)
- [analysis_graphs/02_model_family_comparison_readable.png](analysis_graphs/02_model_family_comparison_readable.png)
- [analysis_graphs/03_preprocessing_impact_readable.png](analysis_graphs/03_preprocessing_impact_readable.png)
- [analysis_graphs/04_hyper_tuned_vs_not_readable.png](analysis_graphs/04_hyper_tuned_vs_not_readable.png)
- [analysis_graphs/05_precision_recall_scatter_readable.png](analysis_graphs/05_precision_recall_scatter_readable.png)
- [analysis_graphs/08_clahe_stage_vs_final_readable.png](analysis_graphs/08_clahe_stage_vs_final_readable.png)
