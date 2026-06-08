# MasterCard Analytics Project

A comprehensive data analytics and machine learning project for transaction data analysis, merchant segmentation, forecasting, and causal inference.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Data Structure](#data-structure)
- [Notebooks](#notebooks)
- [Source Code](#source-code)
- [SQL Queries](#sql-queries)
- [Usage](#usage)
- [Dependencies](#dependencies)

## 🎯 Overview

This project provides end-to-end analytics workflows for:
- **Data Exploration**: Understanding transaction patterns and data quality
- **KPI Analysis**: Key performance indicators and business metrics
- **Forecasting**: Time series predictions using Prophet and ARIMA
- **Adoption Prediction**: Machine learning models to predict merchant adoption
- **Segmentation**: RFM-based merchant segmentation
- **Causal Inference**: A/B testing, DiD, and Propensity Score Matching
- **Anomaly Detection**: Identifying unusual transaction patterns

## 📁 Project Structure

```
MasterCard/
├── data/
│   ├── raw/                    # Raw transaction data
│   ├── processed/              # Cleaned and processed data
│   └── external/              # External reference data
├── notebooks/                  # Jupyter notebooks for analysis
│   ├── 01_data_exploration.ipynb
│   ├── 02_kpi_analysis.ipynb
│   ├── 03_forecasting.ipynb
│   ├── 04_adoption_prediction.ipynb
│   ├── 05_segmentation.ipynb
│   ├── 06_experimentation_causal.ipynb
│   └── 07_anomaly_detection.ipynb
├── src/                        # Python modules
│   ├── analytics/             # Analytics functions
│   ├── data_processing/       # Data cleaning utilities
│   ├── models/                # ML model implementations
│   └── utils/                 # Helper functions
├── sql/                        # SQL query files
├── dashboards/                 # Dashboard files
├── records/                    # Output files and reports
└── requirements.txt           # Python dependencies
```

## 🚀 Setup

### Prerequisites

- Python 3.8 or higher
- pip or conda package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd MasterCard
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Optional Dependencies

Some features require additional packages:
- **Prophet**: For time series forecasting (`pip install prophet`)
- **LightGBM**: For gradient boosting models (`pip install lightgbm`)
- **causalml**: For advanced causal inference methods (`pip install causalml`)

## 📊 Data Structure

### Input Data Files

#### `data/raw/transactions_raw.csv`
Raw transaction data containing:
- `transaction_id`: Unique transaction identifier
- `merchant_id`: Merchant identifier
- `transaction_date`: Date of transaction
- `amount_usd`: Transaction amount in USD
- Additional transaction attributes

#### `data/external/corridor_meta.csv`
Corridor metadata including:
- Corridor information
- Geographic and business metadata

#### `data/processed/merchant_features.csv`
Engineered features per merchant:
- `merchant_id`: Merchant identifier
- `avg_txn_value`: Average transaction value
- `txn_frequency`: Transaction frequency
- `recency_days`: Days since last transaction
- `churn_risk_score`: Churn risk assessment
- Additional merchant characteristics

### Output Data

- `data/processed/transactions_clean.csv`: Cleaned transaction data
- `records/daily_anomalies.csv`: Identified anomalous transactions

## 📓 Notebooks

### 01 - Data Exploration
**Purpose**: Initial data inspection and quality assessment
- Data loading and basic statistics
- Missing value analysis
- Distribution visualizations
- Data quality checks

### 02 - KPI Analysis
**Purpose**: Calculate and visualize key performance indicators
- Revenue metrics
- Transaction volume analysis
- Merchant activity KPIs
- Time-based aggregations

### 03 - Forecasting
**Purpose**: Time series forecasting for transaction volumes
- Prophet forecasting model
- ARIMA model implementation
- Ensemble forecasting (averaging predictions)
- Forecast visualization and evaluation

### 04 - Adoption Prediction
**Purpose**: Predict merchant adoption likelihood
- Feature engineering and encoding
- Logistic Regression baseline
- XGBoost and LightGBM models
- Model comparison with ROC curves
- Feature importance analysis

### 05 - Segmentation
**Purpose**: RFM-based merchant segmentation
- Recency, Frequency, Monetary scoring
- RFM score calculation
- Segmentation analysis
- Segment characteristics

### 06 - Experimentation & Causal Inference
**Purpose**: A/B testing and causal effect estimation
- A/B test simulation and statistical testing
- Difference-in-Differences (DiD) analysis
- Propensity Score Matching (PSM)
- Treatment effect estimation
- Balance checks and validation

### 07 - Anomaly Detection
**Purpose**: Identify unusual transaction patterns
- Statistical outlier detection
- Daily aggregation and threshold-based detection
- Anomaly visualization
- Export of anomalous records

## 💻 Source Code

### Analytics Modules (`src/analytics/`)

- **`kpi_calculator.py`**: Calculate KPIs and business metrics
- **`segmentation.py`**: RFM segmentation functions
- **`causal_analysis.py`**: Causal inference utilities

### Data Processing (`src/data_processing/`)

- **`data_cleaning.py`**: Data cleaning and preprocessing functions
  - `load_transactions()`: Load raw transaction data
  - `basic_clean()`: Basic data cleaning operations
  - `save_clean()`: Save cleaned data

### Models (`src/models/`)

- **`forecasting_model.py`**: Time series forecasting models
- **`classification_model.py`**: Classification model implementations
- **`anamoly_detection.py`**: Anomaly detection algorithms

### Utilities (`src/utils/`)

- **`helper_functions.py`**: Common utility functions

## 📝 SQL Queries

Located in `sql/` directory:
- **`adoption_patterns.sql`**: SQL queries for adoption analysis
- **`churn_analysis.sql`**: Churn prediction queries
- **`corridor_efficiency.sql`**: Corridor performance analysis

## 🔧 Usage

### Running Notebooks

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Navigate to the `notebooks/` directory

3. Open and run notebooks sequentially:
   - Start with `01_data_exploration.ipynb` to understand the data
   - Proceed through notebooks in numerical order

### Using Python Modules

Example: Cleaning transaction data
```python
from src.data_processing.data_cleaning import load_transactions, basic_clean, save_clean

# Load and clean data
df = load_transactions('data/raw/transactions_raw.csv')
df_clean = basic_clean(df)
save_clean(df_clean, 'data/processed/transactions_clean.csv')
```

Example: KPI Calculation
```python
from src.analytics.kpi_calculator import calculate_revenue_kpis

kpis = calculate_revenue_kpis(df_transactions)
print(kpis)
```

### Command Line Usage

Example: Run data cleaning script
```bash
python src/data_processing/data_cleaning.py [input_path] [output_path]
```

## 📦 Dependencies

Core dependencies (see `requirements.txt`):

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Plotting and visualization
- **seaborn**: Statistical data visualization
- **scikit-learn**: Machine learning algorithms
- **xgboost**: Gradient boosting framework
- **lightgbm**: Fast gradient boosting
- **prophet**: Time series forecasting
- **statsmodels**: Statistical modeling
- **causalml**: Causal machine learning (optional)
- **sqlalchemy**: SQL toolkit
- **tableauhyperapi**: Tableau integration (optional)

## 🔍 Notes

- All paths in notebooks are relative to the project root
- Data files should be placed in their respective directories under `data/`
- Results and outputs are saved to the `records/` directory
- The project uses consistent date formatting: 'YYYY-MM-DD'

## 🤝 Contributing

When contributing:
1. Follow the existing notebook structure
2. Use relative paths for data access
3. Include clear comments and markdown explanations
4. Update this README if adding new features


