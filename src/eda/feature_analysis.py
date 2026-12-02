
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance



def perform_binning(df):

    print("\n========== BINNING ANALYSIS ==========")

    df = df.copy()

    df["Tool wear category"] = pd.qcut(
        df["Tool wear [min]"],
        q=3,
        labels=["Low", "Medium", "High"]
    )

    print("\nTool Wear Category Distribution:")
    print(df["Tool wear category"].value_counts())

    print("\nFailure Distribution by Tool Wear Category:")
    print(
        pd.crosstab(
            df["Tool wear category"],
            df["Machine failure"]
        )
    )

    return df


def encode_categorical_features(df):

    print("\n========== CATEGORICAL ENCODING ==========")

    df = df.copy()

    encoded_df = pd.get_dummies(
        df,
        columns=["Type"],
        dtype=int
    )

    print("\nEncoded Type Columns:")

    print(
        encoded_df[
            ["Type_H", "Type_L", "Type_M"]
        ].head(10)
    )

    print("\nUpdated Dataset Shape:")
    print(encoded_df.shape)

    return encoded_df


def calculate_feature_importance(df):

    print("\n========== FEATURE IMPORTANCE ANALYSIS ==========")

    # Select only valid input features
    numeric_features = [
        "Air temperature [K]",
        "Process temperature [K]",
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Tool wear [min]"
    ]

    categorical_features = ["Type"]

    selected_features = numeric_features + categorical_features

    X = df[selected_features].copy()
    y = df["Machine failure"].copy()

    # Split data while preserving failure-class proportions
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Encode categorical feature
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_features
            ),
            (
                "numerical",
                "passthrough",
                numeric_features
            )
        ]
    )

    # Random Forest model
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    class_weight="balanced",
                    random_state=42,
                    n_jobs=-1
                )
            )
        ]
    )

    # Train model
    model.fit(X_train, y_train)

    print("\nModel training completed.")

    # Calculate permutation importance on unseen test data
    importance = permutation_importance(
        model,
        X_test,
        y_test,
        n_repeats=10,
        random_state=42,
        scoring="average_precision",
        n_jobs=-1
    )

    importance_df = pd.DataFrame({
        "Feature": selected_features,
        "Importance": importance.importances_mean,
        "Importance Std": importance.importances_std
    })

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    print("\nFeature Importance Ranking:")
    print(importance_df.to_string(index=False))

    return importance_df
