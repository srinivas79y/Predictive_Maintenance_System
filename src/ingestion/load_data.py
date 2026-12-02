import pandas as pd
from pathlib import Path


def load_dataset():

    # Locate project root
    project_root = Path(__file__).resolve().parents[2]

    # Dataset path
    dataset_path = project_root / "data" / "raw" / "ai4i2020.csv"

    # Check whether dataset exists
    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {dataset_path}"
        )

    # Load dataset
    df = pd.read_csv(dataset_path)

    print("Dataset loaded successfully!")
    print("Number of records:", df.shape[0])
    print("Number of columns:", df.shape[1])

    return df

def inspect_dataset(df):

    print("\n========== DATASET OVERVIEW ==========")

    # Dataset dimensions
    print("\nDataset Shape:")
    print(df.shape)

    # Column names
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Data types and non-null counts
    print("\nDataset Information:")
    df.info()

    # Statistical summary
    print("\nStatistical Summary:")
    print(df.describe())

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    # Target distribution
    print("\nMachine Failure Distribution:")
    print(df["Machine failure"].value_counts())

    print("\nMachine Failure Percentage:")
    print(
        df["Machine failure"]
        .value_counts(normalize=True) * 100
    )

if __name__ == "__main__":
    df = load_dataset()
    print("\nFirst Five Records:")
    print(df.head())

    inspect_dataset(df)