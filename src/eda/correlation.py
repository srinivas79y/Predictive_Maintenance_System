
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency


NUMERIC_FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]


def calculate_numeric_correlations(df):

    print("\n========== NUMERIC CORRELATION ANALYSIS ==========")

    # Include the target variable
    selected_columns = NUMERIC_FEATURES + ["Machine failure"]

    correlation_matrix = df[selected_columns].corr(
        method="pearson"
    )

    print("\nPearson Correlation Matrix:")
    print(correlation_matrix)

    # Correlation of each feature with machine failure
    target_correlation = correlation_matrix["Machine failure"].drop(
        "Machine failure"
    ).sort_values(ascending=False)

    print("\nCorrelation with Machine Failure:")
    print(target_correlation)

    return correlation_matrix, target_correlation


def calculate_categorical_association(df):

    print("\n========== CATEGORICAL ASSOCIATION ANALYSIS ==========")

    # Type versus machine failure
    contingency_table = pd.crosstab(
        df["Type"],
        df["Machine failure"]
    )

    print("\nMachine Type vs Machine Failure:")
    print(contingency_table)

    # Chi-square test
    chi2, p_value, dof, expected = chi2_contingency(
        contingency_table
    )

    # Cramer's V
    total = contingency_table.to_numpy().sum()
    rows, cols = contingency_table.shape

    denominator = total * min(rows - 1, cols - 1)

    cramers_v = np.sqrt(chi2 / denominator)

    print("\nChi-square statistic:", chi2)
    print("P-value:", p_value)
    print("Degrees of freedom:", dof)
    print("Cramer's V:", cramers_v)

    return contingency_table, cramers_v


def generate_correlation_analysis(df):

    numeric_results = calculate_numeric_correlations(df)

    categorical_results = calculate_categorical_association(df)

    return {
        "numeric": numeric_results,
        "categorical": categorical_results
    }
