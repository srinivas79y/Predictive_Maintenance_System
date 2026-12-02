
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import MinMaxScaler


# Continuous numerical features to normalize
NUMERIC_FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]


def check_missing_values(df):

    print("\n========== MISSING VALUE CHECK ==========")

    missing_values = df.isnull().sum()

    print(missing_values)

    total_missing = missing_values.sum()

    print("\nTotal missing values:", total_missing)

    if total_missing == 0:
        print("No missing values found.")
    else:
        print("Missing values detected.")


def impute_numeric_values(df):

    print("\n========== NUMERIC IMPUTATION ==========")

    df = df.copy()

    for column in NUMERIC_FEATURES:

        missing_count = df[column].isnull().sum()

        if missing_count > 0:

            median_value = df[column].median()

            df[column] = df[column].fillna(median_value)

            print(
                f"{column}: Imputed {missing_count} "
                f"missing values using median."
            )

        else:
            print(f"{column}: No imputation required.")

    return df


def normalize_data(df):

    print("\n========== NORMALIZATION ==========")

    df = df.copy()

    scaler = MinMaxScaler()

    df[NUMERIC_FEATURES] = scaler.fit_transform(
        df[NUMERIC_FEATURES]
    )

    print("Min-Max normalization completed.")

    return df


def preprocess_data(df):

    print("\n========== DATA PREPROCESSING STARTED ==========")

    check_missing_values(df)

    df = impute_numeric_values(df)

    print("\nData types:")
    print(df.dtypes)

    df = normalize_data(df)

    print("\n========== DATA PREPROCESSING COMPLETED ==========")

    return df


def save_processed_data(df):

    # Locate project root
    project_root = Path(__file__).resolve().parents[2]

    # Create processed data directory
    output_dir = project_root / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save processed dataset
    output_path = output_dir / "ai4i2020_processed.csv"

    df.to_csv(output_path, index=False)

    print("\nProcessed dataset saved successfully!")
    print("Output location:", output_path)

    return output_path