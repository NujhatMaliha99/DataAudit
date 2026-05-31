# DataAudit Pro — Dataset Quality Analyzer for ML

DataAudit Pro is a Python-based dataset quality analyzer for CSE students, data science learners, and AI/ML researchers.

It scans CSV datasets and generates a quality report before machine learning model training.

## Features

- CSV dataset loading
- Dataset shape summary
- Column type detection
- Missing value analysis
- Duplicate row detection
- Numeric statistics
- Categorical statistics
- Class imbalance analysis
- Outlier detection using IQR
- Correlation analysis
- Data quality score
- Cleaning suggestions
- CSV report export
- HTML report export
- Sample dataset included
- Modular Python structure
- Tests included

## Tech Stack

- Python 3
- pandas
- numpy
- matplotlib

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py analyze examples/sample_students.csv --target passed
python main.py analyze examples/sample_students.csv --target passed --html --csv
python main.py preview examples/sample_students.csv
python main.py columns examples/sample_students.csv
```

## GitHub Description

A Python-based dataset quality analyzer that detects missing values, duplicates, outliers, class imbalance, and data quality issues before ML training.
