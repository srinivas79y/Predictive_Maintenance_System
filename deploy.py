
from prefect import flow

if __name__ == "__main__":
    flow.from_source(
        source="https://github.com/srinivas79y/Predictive_Maintenance_System.git",
        entrypoint="src/dataops/pipeline.py:predictive_maintenance_pipeline",
    ).deploy(
        name="predictive-maintenance-deployment",
        work_pool_name="predictive-maintenance-pool",
        job_variables={
            "pip_packages": [
            "prefect==3.9.6",
            "pandas==3.1.2",
            "numpy==2.5.5",
            "scikit-learn==1.9.1",
            "matplotlib==3.11.2",
            "seaborn==0.13.2",
            ]
        },
    )
 