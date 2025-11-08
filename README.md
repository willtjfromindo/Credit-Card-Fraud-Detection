# Credit Card Fraud Detection

Trying out different ML models to detect fraudulent credit card transactions.

## Overview

Testing different ML algorithms and sampling techniques for credit card fraud detection. The dataset is pretty imbalanced (approximately 3.45% of transactions are fraudulent, making it a challenging real-world scenario) so trying SMOTE and undersampling to balance it out.
## Setup

Install dependencies:
```bash
pip install -r requirements.txt
```

Make sure you have Python 3.8+ and Jupyter installed.

## Project Structure

```
Preprocessing/          - EDA notebooks
Model/                  - Training notebooks
requirements.txt        - Dependencies
```

## Usage

Start with the EDA notebooks in `Preprocessing/`, then run the model notebooks in `Model/`. Make sure your data file is named `train_eda.csv` or update the paths in the notebooks.

## What's in here

- LightGBM, XGBoost, CatBoost models for transaction classification
- Logistic Regression and Naive Bayes (baseline models)
- SMOTE and undersampling to handle imbalanced data (fraud is rare)
- Some hyperparameter tuning with Hyperopt
- Feature importance analysis

## Results

Using ROC-AUC, precision, recall, F1-score to compare models.

## Notes

- Training can take a while depending on dataset size
- Hyperparameter optimization is computationally intensive
- Make sure you have enough disk space for data processing

