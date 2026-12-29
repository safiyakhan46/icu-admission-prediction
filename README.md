# Predicting ICU Admission in Cardiovascular and Cardiometabolic Patients

Machine learning pipeline developed for an MPH thesis at Alfaisal University (Oct–Dec 2026).
I was responsible for the machine learning component: feature engineering, model
development, evaluation and interpretation.

> **Data notice:** The study used de-identified electronic health record data from a Saudi
> tertiary academic hospital under institutional ethics approval. No patient data, thesis
> text or study results are included in this repository. The code expects the data in a
> local `data/` folder, which is excluded by `.gitignore`.

## Research question
Can routinely collected demographic and diagnosis data predict which hospitalised
cardiovascular and cardiometabolic patients will need ICU admission, and how do
Logistic Regression, Random Forest and XGBoost compare?

## Approach
1. **Feature engineering** – flagged each condition (e.g. diabetes, heart failure,
   cardiomyopathy) across all 12 diagnosis fields per encounter instead of a single
   primary-diagnosis category.
2. **Modelling** – Logistic Regression, Random Forest and XGBoost with a stratified
   80/20 train/test split and 5-fold cross-validation on the training set.
3. **Evaluation** – ROC-AUC with bootstrapped paired comparisons between models;
   sensitivity, specificity, PPV and NPV at sensitivity-focused thresholds; calibration.
   Accuracy is reported but not used for comparison because the outcome is imbalanced.
4. **Interpretation** – SHAP feature importance for the tree-based models.

## Key lessons
- Capturing every recorded diagnosis improved discrimination far more than model choice.
- On imbalanced clinical outcomes, a high-accuracy model can still miss every case;
  threshold choice should follow the clinical cost of a missed patient.

## Repository structure
```
notebooks/
  01_data_exploration.ipynb
  02_data_preparation.ipynb
  03_modelling.ipynb
  04_evaluation_interpretation.ipynb
  05_sensitivity.ipynb
  06_reporting.ipynb
  condition_map.py        # maps diagnosis codes to condition flags
requirements.txt
.gitignore                # keeps all patient data out of the repo
```

## Tech stack
Python · pandas · scikit-learn · XGBoost · SHAP · statsmodels · matplotlib · Jupyter

## Acknowledgements
Thesis by Layal Jiffry, supervised by Dr. Viqaruddin Mohammed, Alfaisal University.
