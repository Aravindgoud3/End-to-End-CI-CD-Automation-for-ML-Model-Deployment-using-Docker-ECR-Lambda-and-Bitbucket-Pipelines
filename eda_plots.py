import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from config import TARGET_COL, NUMERIC_COLS, CATEGORICAL_COLS

OUTPUT_DIR = "eda_outputs"

def create_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def plot_target_distribution(df: pd.DataFrame):
    plt.figure()
    sns.countplot(x=TARGET_COL, data=df)
    plt.title("Target Variable Distribution")
    plt.savefig(f"{OUTPUT_DIR}/target_distribution.png")
    plt.close()

def plot_numerical_distributions(df: pd.DataFrame):
    df[NUMERIC_COLS].hist(figsize=(12, 10))
    plt.suptitle("Numerical Feature Distributions")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/numerical_distributions.png")
    plt.close()

def plot_categorical_distributions(df: pd.DataFrame):
    for col in CATEGORICAL_COLS:
        plt.figure()
        sns.countplot(y=col, data=df)
        plt.title(f"{col} Distribution")
        plt.tight_layout()
        plt.savefig(f"{OUTPUT_DIR}/{col}_distribution.png")
        plt.close()

def plot_correlation_heatmap(df: pd.DataFrame):
    plt.figure(figsize=(10, 8))
    corr = df[NUMERIC_COLS].corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Numerical Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/correlation_heatmap.png")
    plt.close()

def run_eda_plots(df: pd.DataFrame):
    create_output_dir()
    plot_target_distribution(df)
    plot_numerical_distributions(df)
    plot_categorical_distributions(df)
    plot_correlation_heatmap(df)
