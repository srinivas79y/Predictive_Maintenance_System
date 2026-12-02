# Predictive Maintenance System for Industrial Machines

## 1. Project Overview

The Predictive Maintenance System aims to analyze industrial machine operating parameters and identify patterns associated with machine failures.

The project uses data science techniques to explore machine performance, understand failure patterns, and identify important operating parameters that may help anticipate machine failures.

The objective is to develop a cloud-based data science application with an automated data pipeline, monitoring capabilities, and API access.

## 2. Business Problem

Unexpected industrial machine failures can result in production downtime, increased maintenance costs, and reduced operational efficiency.

Traditional maintenance approaches, such as reactive and fixed-schedule maintenance, may not always identify potential failures at the right time.

This project explores machine operating data to identify patterns associated with machine failures and support predictive maintenance activities.

## 3. Dataset Information

- **Dataset Name:** AI4I 2020 Predictive Maintenance Dataset
- **Source:** UCI Machine Learning Repository
- **Number of Records:** 10,000
- **Number of Columns:** 14
- **Data Type:** Synthetic industrial machine operating data

### Dataset Source

https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

### Key Features

The dataset contains the following machine operating parameters:

- Air temperature
- Process temperature
- Rotational speed
- Torque
- Tool wear
- Machine type
- Machine failure indicators

The dataset also contains identifiers and failure-type indicators.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Primary programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Data preprocessing and machine learning |
| SciPy | Statistical analysis |
| VS Code | Development environment |
| Git and GitHub | Version control and collaboration |

## 5. Project Structure

```text
Predictive_Maintenance_System/
│
├── data/
│   ├── raw/
│   │   └── ai4i2020.csv
│   │
│   └── processed/
│       └── ai4i2020_processed.csv
│
├── src/
│   ├── __init__.py
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── preprocess.py
│   │
│   ├── eda/
│   │   ├── __init__.py
│   │   ├── statistics.py
│   │   ├── correlation.py
│   │   ├── feature_analysis.py
│   │   └── visualizations.py
│   │
│   ├── dataops/
│   │
│   └── api/
│
├── tests/
│   ├── test_statistics.py
│   ├── test_correlation.py
│   ├── test_feature_analysis.py
│   └── test_visualizations.py
│
├── outputs/
│   ├── figures/
│   └── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Implementation Details

### 6.1 Business Understanding

Identified the business problem of industrial machine failures and the need to analyze operating parameters to support predictive maintenance.

### 6.2 Data Ingestion

- Identified the AI4I 2020 Predictive Maintenance Dataset.
- Downloaded the dataset from the UCI Machine Learning Repository.
- Implemented a reusable data-loading function.
- Loaded 10,000 records containing 14 columns.

**Implementation:** `src/ingestion/load_data.py`

### 6.3 Data Pre-processing

Implemented the following preprocessing activities:

- Checked missing values across dataset columns.
- Implemented median imputation for numerical features.
- Displayed data types.
- Applied Min-Max normalization to five continuous numerical operating parameters.
- Saved the processed dataset separately.

**Implementation:** `src/preprocessing/preprocess.py`

**Output:** `data/processed/ai4i2020_processed.csv`

Note: The original dataset contains no missing values. Therefore, the imputation logic was implemented, but no actual imputation was required for this dataset.

### 6.4 Exploratory Data Analysis (EDA)

The following EDA activities have been implemented:

**Statistical Analysis**
- Dataset dimensions and data types.
- Summary statistics.
- Machine type distribution.
- Machine failure distribution.
- Comparison of operating parameters by machine failure status.

**Correlation Analysis**
- Pearson correlation coefficients.
- Correlation analysis between numerical features.
- Chi-square test for categorical association.
- Cramér's V for measuring categorical association.

**Binning**
- Categorized tool wear into Low, Medium and High groups using quantile-based binning.
- Analyzed machine failure distribution across the tool wear categories.

**Categorical Encoding**
- Applied One-Hot Encoding to the machine Type feature.
- Generated separate binary columns for machine types H, L and M.

**Feature Importance**
- Used a Random Forest Classifier.
- Applied stratified train-test splitting.
- Used class weighting to account for imbalanced failure classes.
- Applied permutation importance to identify influential features.

**Data Visualization**

Generated univariate and bivariate visualizations, including:

- Numerical feature distribution histograms.
- Machine failure distribution.
- Numerical feature box plots.
- Correlation heatmap.
- Torque vs rotational speed scatter plot.
- Operating parameter comparisons by machine failure status.
- Machine failure rate by machine type.

**Implementations:**
- `src/eda/statistics.py`
- `src/eda/correlation.py`
- `src/eda/feature_analysis.py`
- `src/eda/visualizations.py`

**Visualization Output:** `outputs/figures/`

## 7. Local Setup Instructions

### Prerequisites

- Python 3.12
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone <GITHUB_REPOSITORY_URL>
cd Predictive_Maintenance_System
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Execute the Project

Run the relevant test scripts from the project root to verify individual modules.

For example:

```bash
python tests/test_statistics.py
```

The test scripts can be used to verify the statistical analysis, correlation analysis, feature analysis and visualizations.

## 8. Current Development Status

| Assignment Section | Description | Status |
|---|---|---|
| 1.1 | Business Understanding | Completed |
| 1.2 | Data Ingestion | Completed |
| 1.3 | Data Pre-processing | Completed |
| 1.4 | Exploratory Data Analysis | Completed |
| 1.5 | DataOps Automation | Pending |
| 3.1 | Retrieve Application Details through APIs | Pending |
| 3.2 | Display Application Details | Pending |
| 3.3 | API Testing and Documentation | Pending |

## 9. Future Development

The remaining development activities include:

- Automating preprocessing and EDA activities using a DataOps pipeline.
- Scheduling pipeline execution at two-minute intervals.
- Implementing execution logging and monitoring.
- Displaying pipeline activity on a cloud dashboard.
- Integrating built-in APIs to retrieve application and deployment details.
- Testing API endpoints and documenting request and response details.

## 10. Dataset Attribution

AI4I 2020 Predictive Maintenance Dataset, UCI Machine Learning Repository.

Original dataset source:

https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

Refer to the original dataset page for licensing and attribution requirements.