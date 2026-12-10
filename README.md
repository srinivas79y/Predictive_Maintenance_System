# Predictive Maintenance System for Industrial Machines

## 1. Project Overview

The Predictive Maintenance System aims to analyse industrial machine operating conditions and identify patterns associated with machine failures.

The project uses the **AI4I 2020 Predictive Maintenance Dataset** to perform data ingestion, preprocessing, exploratory data analysis (EDA), feature analysis and automated data pipeline execution.

The pipeline is orchestrated using Prefect and deployed to Prefect Cloud for remote execution, monitoring and scheduling.

## 2. Business Understanding

### Business Problem

Unexpected machine failures can lead to production downtime, increased maintenance costs and reduced operational efficiency.

The objective of this project is to analyse machine operating parameters and identify relationships between these parameters and machine failures.

### Project Objectives

- Understand machine operating conditions and failure patterns.
- Perform data cleaning and preprocessing.
- Explore relationships between operating parameters and machine failures.
- Identify important features associated with machine failures.
- Automate preprocessing and EDA activities using a DataOps pipeline.
- Monitor pipeline execution through Prefect Cloud.

## 3. Dataset Information

**Dataset:** AI4I 2020 Predictive Maintenance Dataset

**Source:** UCI Machine Learning Repository

**Dataset URL:** https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

### Dataset Details

| Attribute | Description |
|---|---|
| Total records | 10,000 |
| Total columns | 14 |
| Target variable | Machine failure |
| Dataset type | Synthetic predictive maintenance dataset |
| Missing values | 0 |

The dataset contains machine operating parameters such as:

- Air temperature
- Process temperature
- Rotational speed
- Torque
- Tool wear
- Machine type

The target variable `Machine failure` indicates whether a machine failure occurred.

The dataset also contains failure-mode indicators such as TWF, HDF, PWF, OSF and RNF. These are not used as predictors when analysing machine failure to avoid target leakage.

## 4. Technology Stack

### Programming Language
- Python 3.12.10

### Data Processing and Analysis
- Pandas
- NumPy
- SciPy

### Machine Learning
- Scikit-learn
- Random Forest Classifier
- Permutation Feature Importance

### Data Visualization
- Matplotlib
- Seaborn

### DataOps and Workflow Orchestration
- Prefect 3.9.6
- Prefect Cloud
- Prefect Managed Work Pool

### Version Control
- Git
- GitHub

### Development Environment
- Visual Studio Code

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
│   └── dataops/
│       ├── __init__.py
│       └── pipeline.py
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
├── deploy.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Implementation Details

### 6.1 Data Ingestion

The AI4I 2020 dataset is loaded from the raw data directory.

The ingestion module:
- Reads the CSV dataset using Pandas.
- Loads the dataset into a DataFrame.
- Displays dataset dimensions and initial records.
- Makes the dataset available for subsequent processing and analysis.

### 6.2 Data Preprocessing

The preprocessing module performs the following activities:

1. Checks for missing values.
2. Identifies numerical and categorical columns.
3. Implements median imputation for numerical columns.
4. Displays the data types of the columns.
5. Applies Min-Max normalization to continuous operating parameters.
6. Saves the processed dataset in the processed data directory.

**Missing Value Observation:**

The original dataset contains zero missing values. Median imputation logic is implemented as part of the preprocessing workflow, although no actual missing values required imputation in this dataset.

### 6.3 Exploratory Data Analysis (EDA)

The EDA module performs statistical analysis, correlation analysis, feature analysis and visualization.

#### A. Statistical Analysis

- Dataset dimensions and data types.
- Descriptive statistics.
- Machine type distribution.
- Machine failure distribution.
- Comparison of operating parameter averages based on failure status.

#### B. Correlation Analysis

- Pearson correlation coefficients for numerical variables.
- Chi-square test for categorical relationships.
- Cramér's V for measuring categorical association.

#### C. Feature Analysis

- Quantile-based binning of tool wear into Low, Medium and High categories.
- One-hot encoding of machine type.
- Random Forest-based feature analysis.
- Permutation feature importance.

Failure-mode indicator columns are excluded from the predictor variables to prevent target leakage.

#### D. Data Visualization

Univariate and bivariate visualizations are generated to understand the distribution and relationships of machine operating parameters.

The project generates 19 visualizations:

- 11 univariate charts.
- 8 bivariate charts.

All generated figures are saved in `outputs/figures/`.

## 7. DataOps Pipeline Automation

The data preprocessing and EDA activities are automated using Prefect.

The workflow is implemented in:

`src/dataops/pipeline.py`

### Pipeline Tasks

The Prefect flow consists of six sequential tasks:

| Task | Description |
|---|---|
| Load Dataset | Loads the AI4I dataset |
| Preprocess Dataset | Performs preprocessing and saves processed data |
| Generate Statistics | Generates descriptive statistical summaries |
| Correlation Analysis | Performs numerical and categorical correlation analysis |
| Feature Analysis | Performs binning, encoding and feature importance analysis |
| Generate Visualizations | Generates and saves EDA charts |

### Pipeline Execution Flow

```text
              Start
                |
                v
          Load Dataset
                |
                v
       Preprocess Dataset
                |
                v
       Generate Statistics
                |
                v
       Correlation Analysis
                |
                v
         Feature Analysis
                |
                v
      Generate Visualizations
                |
                v
               End
```

### Prefect Cloud Configuration

| Configuration | Value |
|---|---|
| Orchestration tool | Prefect 3.9.6 |
| Cloud platform | Prefect Cloud |
| Work pool type | Prefect Managed |
| Work pool name | predictive-maintenance-pool |
| Deployment name | predictive-maintenance-deployment |
| Source repository | GitHub |
| Execution schedule | Every 2 minutes |

### Deployment and Execution

The deployment configuration is maintained in `deploy.py`.

To register or update the deployment:

```bash
python deploy.py
```

To manually trigger a deployment run:

```bash
prefect deployment run "Predictive Maintenance DataOps Pipeline/predictive-maintenance-deployment"
```

### Automated Scheduling

The deployment is configured with an interval schedule of 120 seconds.

The schedule was verified through Prefect Cloud, where automatically triggered runs appeared approximately two minutes apart.

### Monitoring and Logging

Prefect Cloud provides:

- Flow execution status.
- Individual task execution status.
- Execution duration.
- Task-level logs.
- Flow-level logs.
- Deployment and work pool information.

The remote pipeline execution was successfully tested, with all six tasks completing successfully.

## 8. Installation and Setup

### Prerequisites

- Python 3.12.10
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/srinivas79y/Predictive_Maintenance_System.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Predictive_Maintenance_System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 9. Running the Project

### Run the Data Pipeline Locally

```bash
python -m src.dataops.pipeline
```

### Run the Deployment Script

```bash
python deploy.py
```

### Trigger a Remote Deployment Run

```bash
prefect deployment run "Predictive Maintenance DataOps Pipeline/predictive-maintenance-deployment"
```

Prefect Cloud authentication and workspace configuration are required for remote deployment operations.

## 10. Key Implementation Observations

- The dataset contains 10,000 records and 14 columns.
- The original dataset has no missing values.
- Tool wear was divided into three quantile-based categories for analysis.
- The high tool-wear category showed a higher observed machine failure rate than the low and medium categories.
- Machine type showed a statistically significant but very small association with machine failure.
- Rotational speed and torque showed relatively high permutation feature importance in the Random Forest analysis.
- The DataOps pipeline successfully executed remotely through Prefect Cloud.
- All six pipeline tasks completed successfully during the remote execution test.
- Automatic execution at two-minute intervals was verified.

Feature importance results indicate model-specific predictive relevance and should not be interpreted as causal relationships.

## 11. Current Project Status

| Assignment Section | Description | Status |
|---|---|---|
| 1.1 | Business Understanding | Completed |
| 1.2 | Data Ingestion | Completed |
| 1.3 | Data Preprocessing | Completed |
| 1.4 | Exploratory Data Analysis | Completed |
| 1.5 | DataOps Pipeline Automation | Completed |
| 2 | API Access | Pending |

**Sub-objective 1 – Data Pipeline: Implementation and testing completed.**

**Sub-objective 2 – API Access: Implemented and tested in `api_demo.py`. The deployment, flow, and flow-run GET requests returned HTTP 200 OK. The script checks for unsuccessful responses and displays the returned metadata.**

## 12. Dataset Attribution

The project uses the AI4I 2020 Predictive Maintenance Dataset provided by the UCI Machine Learning Repository.

Dataset reference:

https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

The dataset is synthetic and was designed to reflect predictive maintenance scenarios in industrial environments.

## 13. Repository

GitHub Repository:

https://github.com/srinivas79y/Predictive_Maintenance_System

## 14. Prefect Cloud Links

| Resource | Link |
|---|---|
| Prefect Cloud Workspace | https://app.prefect.cloud/account/2c48cfd8-66c9-40cb-943d-bc72a475d2d0/workspace/4810a81a-977f-46d0-9404-a077a2c61f46 |
| Prefect Cloud | https://app.prefect.cloud/ |
| Official Prefect Documentation | https://docs.prefect.io/ |

**Workspace:** predictive-maintenance/default

**Deployment:** predictive-maintenance-deployment

**Work Pool:** predictive-maintenance-pool

*Note: Access to the Prefect Cloud workspace requires appropriate account permissions and authentication.*
