
from src.ingestion.load_data import load_dataset
from src.eda.feature_analysis import (
    perform_binning,
    encode_categorical_features,
    calculate_feature_importance
)

df = load_dataset()

binned_df = perform_binning(df)

encoded_df = encode_categorical_features(binned_df)

importance_df = calculate_feature_importance(df)
