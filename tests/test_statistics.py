from src.ingestion.load_data import load_dataset
from src.eda.statistics import generate_statistics


# Load original dataset
df = load_dataset()

# Generate statistical analysis
failure_comparison = generate_statistics(df)