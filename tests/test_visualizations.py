
from src.ingestion.load_data import load_dataset

from src.eda.visualizations import (
    plot_correlation_heatmap,
    plot_torque_vs_speed,
    plot_features_by_failure,
    plot_failure_rate_by_type
)

df = load_dataset()

plot_correlation_heatmap(df)

plot_torque_vs_speed(df)

plot_features_by_failure(df)

plot_failure_rate_by_type(df)

print("\nBivariate visualizations completed!")
