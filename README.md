# 🚀 Automated Data Preprocessing Pipeline

An automated and dataset-independent data preprocessing pipeline built with Python.

The system accepts a CSV dataset and automatically performs common data preprocessing tasks such as data validation, missing value handling, duplicate removal, outlier detection, categorical encoding, feature scaling, visualization, and report generation.

---

## 🎯 Project Objective

The goal of this project is to create a reusable preprocessing system that can work with different datasets without requiring dataset-specific preprocessing code.

Instead of manually preprocessing every dataset, the pipeline automatically analyzes and transforms the input data.

---

## ✨ Features

- 📂 Load CSV datasets
- 🔍 Dataset inspection
- ✅ Data validation
- 🧹 Duplicate removal
- 🕳️ Missing value handling
- 📊 Missing value analysis
- 🚨 Outlier detection
- 📦 Boxplot visualization
- 🔤 Categorical encoding
- 📏 Feature scaling
- 🔥 Correlation heatmap
- 📈 Distribution visualization
- ⭐ Data quality score
- 📊 Automated HTML report
- 📝 Pipeline logging
- ⏱️ Execution time measurement
- 💾 Automatic cleaned dataset generation

---

## 🏗️ Project Structure

```text
DATA_PREPROCESSING_PIPELINE/
│
├── data/
│   ├── raw/
│   │   └── input.csv
│   │
│   └── processed/
│       └── cleaned_input.csv
│
├── logs/
│   └── pipeline.log
│
├── reports/
│   ├── report.html
│   └── images/
│       ├── missing_values.png
│       ├── distribution.png
│       ├── correlation_heatmap.png
│       └── boxplot.png
│
├── src/
│   ├── load_data.py
│   ├── inspect_data.py
│   ├── validate_data.py
│   ├── clean_data.py
│   ├── outlier_detection.py
│   ├── encoding.py
│   ├── scaling.py
│   ├── data_quality.py
│   ├── visualization.py
│   ├── report_generator.py
│   ├── save_data.py
│   └── logger.py
│
├── main.py
├── requirements.txt
└── README.md