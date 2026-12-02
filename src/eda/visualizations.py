
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


# Numerical features used for visualization
NUMERIC_FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]


def get_output_directory():

    project_root = Path(__file__).resolve().parents[2]

    output_dir = project_root / "outputs" / "figures"

    output_dir.mkdir(parents=True, exist_ok=True)

    return output_dir


def save_figure(fig, filename):

    output_dir = get_output_directory()

    output_path = output_dir / filename

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Figure saved: {output_path}")


def plot_numeric_distributions(df):

    print("\n========== NUMERIC DISTRIBUTION PLOTS ==========")

    for column in NUMERIC_FEATURES:

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.histplot(
            data=df,
            x=column,
            kde=True,
            ax=ax
        )

        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        save_figure(
            fig,
            f"distribution_{column.replace(' ', '_').replace('[', '').replace(']', '').replace('/', '_')}.png"
        )


def plot_failure_distribution(df):

    print("\n========== FAILURE DISTRIBUTION PLOT ==========")

    fig, ax = plt.subplots(figsize=(7, 5))

    sns.countplot(
        data=df,
        x="Machine failure",
        ax=ax
    )

    ax.set_title("Machine Failure Distribution")
    ax.set_xlabel("Machine Failure (0 = No, 1 = Yes)")
    ax.set_ylabel("Number of Machines")

    save_figure(fig, "machine_failure_distribution.png")


def plot_numeric_boxplots(df):

    print("\n========== NUMERIC BOXPLOTS ==========")

    for column in NUMERIC_FEATURES:

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.boxplot(
            data=df,
            y=column,
            ax=ax
        )

        ax.set_title(f"Box Plot of {column}")
        ax.set_ylabel(column)

        save_figure(
            fig,
            f"boxplot_{column.replace(' ', '_').replace('[', '').replace(']', '').replace('/', '_')}.png"
        )


def plot_correlation_heatmap(df):

    print("\n========== CORRELATION HEATMAP ==========")

    correlation_matrix = df[
        NUMERIC_FEATURES + ["Machine failure"]
    ].corr()

    fig, ax = plt.subplots(figsize=(10, 7))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        ax=ax
    )

    ax.set_title("Correlation Heatmap")

    save_figure(fig, "correlation_heatmap.png")


def plot_torque_vs_speed(df):

    print("\n========== TORQUE VS ROTATIONAL SPEED ==========")

    fig, ax = plt.subplots(figsize=(9, 6))

    sns.scatterplot(
        data=df,
        x="Rotational speed [rpm]",
        y="Torque [Nm]",
        hue="Machine failure",
        alpha=0.5,
        ax=ax
    )

    ax.set_title("Torque vs Rotational Speed")
    ax.set_xlabel("Rotational Speed (rpm)")
    ax.set_ylabel("Torque (Nm)")

    save_figure(fig, "torque_vs_rotational_speed.png")


def plot_features_by_failure(df):

    print("\n========== FEATURE COMPARISON BY FAILURE ==========")

    for column in NUMERIC_FEATURES:

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.boxplot(
            data=df,
            x="Machine failure",
            y=column,
            ax=ax
        )

        ax.set_title(f"{column} by Machine Failure")
        ax.set_xlabel("Machine Failure (0 = No, 1 = Yes)")
        ax.set_ylabel(column)

        save_figure(
            fig,
            f"failure_comparison_{column.replace(' ', '_').replace('[', '').replace(']', '').replace('/', '_')}.png"
        )


def plot_failure_rate_by_type(df):

    print("\n========== FAILURE RATE BY MACHINE TYPE ==========")

    failure_rate = (
        df.groupby("Type")["Machine failure"]
        .mean()
        .mul(100)
        .reset_index(name="Failure Rate")
    )

    print("\nFailure Rate by Machine Type:")
    print(failure_rate)

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=failure_rate,
        x="Type",
        y="Failure Rate",
        ax=ax
    )

    ax.set_title("Machine Failure Rate by Machine Type")
    ax.set_xlabel("Machine Type")
    ax.set_ylabel("Failure Rate (%)")

    save_figure(fig, "failure_rate_by_machine_type.png")
