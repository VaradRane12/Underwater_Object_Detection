# Changes Summary

I updated the project files for readability and local use.

## Why these changes were made

- `model_training_full_settings.json` was updated so the stored experiment paths point to this laptop's workspace instead of the original Windows/Kaggle locations.
- `final_results - final_results.csv` was updated so the important experiment info and training settings appear first, which makes the table easier to read.
- The CSV also keeps the file and artifact paths at the end, so the readable summary is separated from the long path fields.
- Extra hyperparameter columns were added to the CSV so the training configuration is visible in a structured way instead of only inside one long text field.

## Result

The JSON is now usable in this local environment, and the CSV is easier to scan while still preserving the full experiment detail.
