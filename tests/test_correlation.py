from src.ingestion.load_data import load_dataset
from src.eda.correlation import generate_correlation_analysis


# Load original dataset
df = load_dataset()

# Perform correlation analysis
results = generate_correlation_analysis(df)