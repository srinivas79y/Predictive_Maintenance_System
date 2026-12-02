
import pandas as pd


def generate_statistics(df):

    print("\n========== STATISTICAL ANALYSIS ==========")

    # Dataset dimensions
    print("\nDataset Shape:")
    print(df.shape)

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Summary statistics
    print("\nSummary Statistics:")
    print(df.describe())

    # Machine type distribution
    print("\nMachine Type Distribution:")
    print(df["Type"].value_counts())

    # Failure distribution
    print("\nMachine Failure Distribution:")
    print(df["Machine failure"].value_counts())

    # Numerical features
    numeric_features = [
        "Air temperature [K]",
        "Process temperature [K]",
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Tool wear [min]"
    ]

    # Compare parameters for failed and non-failed machines
    print("\nMachine Parameters by Failure Status:")

    failure_comparison = df.groupby(
        "Machine failure"
    )[numeric_features].mean()

    print(failure_comparison)

    return failure_comparison
