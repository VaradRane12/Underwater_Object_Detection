# PPT Text

## Slide 1: Title
Underwater Object Detection Model Comparison

YOLOv5, YOLOv8, and YOLO11 experiments on raw and CLAHE-preprocessed data

[Add one title image here]

## Slide 2: Problem Statement
- Underwater object detection is difficult because objects are small, blurry, and low contrast.
- The goal was to compare different YOLO models and training setups.
- The study focused on both detection performance and box localization quality.

[Add dataset or pipeline image here]

## Slide 3: Models Compared
- YOLOv5 baseline
- YOLOv8 baseline
- YOLOv8 with CLAHE preprocessing
- YOLO11s
- YOLO11m
- YOLO11 small variant

[Add model comparison image here]

## Slide 4: Overall Results
- YOLO11 models performed the best overall.
- YOLO11m achieved the best mAP50 in the set.
- YOLO11s gave a strong balance of precision and recall.
- Raw baselines were useful, but they were not as strong as the newer models.
- The gap between mAP50 and mAP50-95 shows that localization was still the main challenge.

[Add overall ranking graph here]

## Slide 5: Preprocessing and Tuning
- CLAHE was tested to improve underwater contrast.
- CLAHE alone did not give a major improvement.
- Hyperparameter tuning helped more than preprocessing alone.
- Important tuning settings included learning rate, weight decay, warmup, mosaic, mixup, and image size.

[Add preprocessing and tuning comparison graph here]

## Slide 6: Precision and Recall
- Precision shows how many predicted detections were correct.
- Recall shows how many real objects the model found.
- Some runs had good precision but weaker recall, which means they missed objects.
- Longer training helped only when the model and settings were already strong.

[Add precision-recall graph here]

## Slide 7: Best Insight
- The biggest improvement came from newer YOLO11 models, not from preprocessing alone.
- Hyperparameter tuning improved the final CLAHE run.
- The main weakness across the project was the gap between mAP50 and mAP50-95.
- That means the models were better at finding objects than drawing tight boxes around them.

[Add best-results graph here]

## Slide 8: Conclusion
- Raw baselines were useful, but they were not the strongest final solution.
- CLAHE helped visibility, but it did not solve the full problem.
- Hyperparameter tuning improved performance.
- YOLO11 gave the best overall outcome.

[Add final summary image here]
