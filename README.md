# Data Cleaning Pipeline

This project is a Python-based data cleaning utility that automatically detects and fixes common data quality issues in datasets.

## Features

- Detect missing values
- Handle missing values (fill / impute)
- Fix incorrect data types
- Parse date columns
- Remove duplicate rows
- Standardize column names
- Generate cleaning logs
- Output a cleaned dataset

## Project Structure

data-cleaning-pipeline
│
├── data
│   └── raw
│       └── sample_dataset.csv
│
├── logs
│   └── cleaning_log.txt
│
├── output
│   └── cleaned_dataset.csv
│
├── src
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── data_validator.py
│   └── logger.py
│
└── main.py

## Installation

Install required Python libraries:

pip install -r requirements.txt

## Run the Project

Run the pipeline using:

python3 main.py

## Output

After running the project:

Cleaned dataset will be saved in:

output/cleaned_dataset.csv

Cleaning log will be saved in:

logs/cleaning_log.txt