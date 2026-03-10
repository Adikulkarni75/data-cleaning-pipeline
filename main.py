import sys
import os

from src.data_loader import load_data
from src.data_cleaner import clean_data
from src.data_validator import validate_data, save_report
from src.logger import save_log

# File paths
if len(sys.argv) > 1:
    input_file = sys.argv[1]
else:
    input_file = "data/raw/sample_dataset.csv"
output_file = "output/cleaned_dataset.csv"
log_file = "logs/cleaning_log.txt"
report_file = "logs/data_quality_report.txt"

# Create folders if they don't exist
os.makedirs("output", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Load dataset
df = load_data(input_file)

# Validate raw dataset
report = validate_data(df)

print("Data Quality Report:")
print(report)

# Save report to file
save_report(report, report_file)

# Clean the dataset
df_cleaned, log = clean_data(df)

# Save cleaned dataset
df_cleaned.to_csv(output_file, index=False)

# Save cleaning log
save_log(log, log_file)

print("Data cleaning pipeline completed.")