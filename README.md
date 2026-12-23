# 🧹 Automated Data Preprocessing & Data Quality Analysis Pipeline

### A Modular Python-Based Data Cleaning and Machine Learning Preparation System

## 📌 Project Overview

The Automated Data Preprocessing Pipeline is a Python-based application designed to automate essential data cleaning, validation, transformation, and data quality analysis tasks.

Real-world datasets often contain missing values, duplicate records, outliers, inconsistent formats, and other quality issues that affect further analysis and machine learning.

This project provides a structured, modular pipeline that processes raw CSV datasets and generates cleaned datasets, transformed ML-ready data, visualizations, and an HTML report.

## 🎯 Project Objectives

- Automate repetitive data preprocessing operations.
- Improve dataset quality and consistency.
- Identify and handle missing values and duplicate records.
- Detect and analyze potential outliers.
- Evaluate dataset quality using a quality scoring mechanism.
- Prepare datasets for machine learning applications.
- Generate visual reports for better data understanding.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Data transformation |
| Flask | Web application integration |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| HTML | Report generation |

## ⚙️ Key Features

### 1. Dataset Loading & Validation
- Loads CSV datasets.
- Validates dataset availability and structure.
- Inspects rows, columns, and data characteristics.

### 2. Automated Data Cleaning
- Removes duplicate records.
- Handles missing values.
- Performs post-cleaning dataset inspection.

### 3. Outlier Detection
- Identifies potential outliers.
- Generates an outlier summary.

### 4. Data Quality Analysis
- Calculates an initial data quality score out of 100.
- Preserves the original dataset for comparison and reporting.

### 5. Data Visualization

Generates visualizations including:
- Missing value charts.
- Feature distribution charts.
- Correlation heatmaps.
- Boxplots for outlier analysis.

### 6. Data Transformation
- Encodes categorical variables.
- Scales numerical features.
- Prepares transformed data for machine learning workflows.

### 7. Automated Report Generation
- Generates an HTML report.
- Provides insights into the preprocessing results.

### 8. Execution Monitoring
- Tracks pipeline execution time.
- Logs important processing activities.

## 🔄 Project Workflow

```text
       Raw CSV Dataset
              |
              v
       Dataset Loading
              |
              v
       Dataset Validation
              |
              v
      Initial Quality Score
              |
              v
       Data Inspection
              |
              v
      Duplicate Removal
              |
              v
      Missing Value Handling
              |
              v
       Outlier Detection
              |
              v
      Save Cleaned Dataset
              |
              v
      Generate Visualizations
              |
              v
       Generate HTML Report
              |
              v
     Categorical Encoding
              |
              v
       Feature Scaling
              |
              v
     ML-Ready Dataset
```

## 📂 Project Structure

```text
Data_Preprocessing_Pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── logger.py
│   ├── load_data.py
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── save_data.py
│   ├── validate_data.py
│   ├── outlier_detection.py
│   ├── encoding.py
│   ├── scaling.py
│   ├── data_quality.py
│   ├── report_generator.py
│   └── visualization.py
│
├── reports/
│
├── app.py
├── main.py
├── requirements.txt
├── PROJECT_PLAN.md
└── README.md
```

## 🚀 How to Run the Project

### Prerequisites
- Python 3.x
- pip package manager

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### Step 2: Navigate to the project directory

```bash
cd Data_Preprocessing_Pipeline
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Execute the pipeline

```bash
python main.py
```

### Step 6: Provide the dataset path

Enter the path of your CSV dataset when prompted.

The pipeline will execute the preprocessing operations and generate the corresponding outputs.

## 📊 Output Files

The pipeline generates:

| Output | Description |
|---|---|
| cleaned_data.csv | Cleaned dataset |
| transformed_data.csv | Encoded and scaled ML-ready dataset |
| HTML Report | Preprocessing and data quality report |
| Visualizations | Charts for understanding dataset characteristics |

## 💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Designing modular Python applications.
- Automating data preprocessing workflows.
- Handling missing values and duplicate records.
- Applying outlier detection techniques.
- Implementing data quality assessment.
- Performing categorical encoding and feature scaling.
- Generating data visualizations and HTML reports.
- Preparing datasets for machine learning applications.

## 🔮 Future Enhancements

- Support for additional file formats.
- Interactive preprocessing configuration.
- Advanced data quality metrics.
- Enhanced before-and-after comparison dashboards.
- Additional outlier handling techniques.
- Expanded web-based data preprocessing capabilities.

## 👩‍💻 Author

**Maddula Sri Vyshnavi**

B.Tech Computer Science Engineering | Data Analytics

Interested in Data Analytics, Machine Learning, and building practical technology solutions.

---

⭐ If you find this project interesting, feel free to explore the repository!
