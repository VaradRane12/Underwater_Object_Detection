import pandas as pd
import os

# Path to your results.csv (since you're already in the folder, keep it simple)
csv_path = "core_files/results.csv"

# Read CSV
df = pd.read_csv(csv_path)
print(df.columns.tolist())
# Get last row (final epoch)
last = df.iloc[-1]

# Extract metrics
map50 = last["metrics/mAP50(B)"]
map5095 = last["metrics/mAP50-95(B)"]
precision = last["metrics/precision(B)"]
recall = last["metrics/recall(B)"]

# Print nicely
print("\nFinal Metrics:\n")
print(f"mAP50: {map50:.4f}")
print(f"mAP50-95: {map5095:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")

# Save to metrics.txt
with open("metrics.txt", "w") as f:
    f.write("YOLOv8 RAW RESULTS\n\n")
    f.write(f"mAP50: {map50:.4f}\n")
    f.write(f"mAP50-95: {map5095:.4f}\n")
    f.write(f"Precision: {precision:.4f}\n")
    f.write(f"Recall: {recall:.4f}\n")

print("\nmetrics.txt saved successfully!")