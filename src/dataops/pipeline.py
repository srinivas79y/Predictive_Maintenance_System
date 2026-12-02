
from prefect import flow, task, get_run_logger

from src.ingestion.load_data import load_dataset

from src.preprocessing.preprocess import (
    preprocess_data,
    save_processed_data
)

from src.eda.statistics import generate_statistics

from src.eda.correlation import (
    generate_correlation_analysis
)

from src.eda.feature_analysis import (
    perform_binning,
    encode_categorical_features,
    calculate_feature_importance
)

from src.eda.visualizations import (
    plot_numeric_distributions,
    plot_failure_distribution,
    plot_numeric_boxplots,
    plot_correlation_heatmap,
    plot_torque_vs_speed,
    plot_features_by_failure,
    plot_failure_rate_by_type
)


@task(name="Load Dataset")
def ingestion_task():

    logger = get_run_logger()

    logger.info("Starting dataset ingestion.")

    df = load_dataset()

    logger.info(f"Dataset loaded: {df.shape[0]} records, {df.shape[1]} columns.")

    return df


@task(name="Preprocess Dataset")
def preprocessing_task(df):

    logger = get_run_logger()

    logger.info("Starting data preprocessing.")

    processed_df = preprocess_data(df)

    save_processed_data(processed_df)

    logger.info("Data preprocessing completed.")

    return processed_df


@task(name="Generate Statistics")
def statistics_task(df):

    logger = get_run_logger()

    logger.info("Starting statistical analysis.")

    generate_statistics(df)

    logger.info("Statistical analysis completed.")


@task(name="Correlation Analysis")
def correlation_task(df):

    logger = get_run_logger()

    logger.info("Starting correlation analysis.")

    generate_correlation_analysis(df)

    logger.info("Correlation analysis completed.")


@task(name="Feature Analysis")
def feature_analysis_task(df):

    logger = get_run_logger()

    logger.info("Starting feature analysis.")

    binned_df = perform_binning(df)

    encode_categorical_features(binned_df)

    calculate_feature_importance(df)

    logger.info("Feature analysis completed.")


@task(name="Generate Visualizations")
def visualization_task(df):

    logger = get_run_logger()

    logger.info("Generating visualizations.")

    plot_numeric_distributions(df)
    plot_failure_distribution(df)
    plot_numeric_boxplots(df)

    plot_correlation_heatmap(df)
    plot_torque_vs_speed(df)
    plot_features_by_failure(df)
    plot_failure_rate_by_type(df)

    logger.info("All visualizations generated.")


@flow(name="Predictive Maintenance DataOps Pipeline")
def predictive_maintenance_pipeline():

    logger = get_run_logger()

    logger.info("Predictive Maintenance DataOps Pipeline started.")

    # Step 1: Ingestion
    df = ingestion_task()

    # Step 2: Preprocessing
    processed_df = preprocessing_task(df)

    # Step 3: Statistical analysis
    statistics_task(df)

    # Step 4: Correlation analysis
    correlation_task(df)

    # Step 5: Feature analysis
    feature_analysis_task(df)

    # Step 6: Visualization
    visualization_task(df)

    logger.info("Predictive Maintenance DataOps Pipeline completed.")

    return "Pipeline execution successful."


if __name__ == "__main__":

    predictive_maintenance_pipeline()
