import os

import matplotlib

# Use a non-GUI backend so the pipeline works safely
# without opening unnecessary windows.
matplotlib.use("Agg")

import matplotlib.pyplot as plt


# Maximum number of rows used for visualization
MAX_VISUALIZATION_ROWS = 10_000


def get_visualization_sample(df):
    """
    Return a manageable sample of the dataset for visualization.

    The complete dataset is preserved for preprocessing.
    Only visualizations use the sample.
    """

    if df is None or df.empty:
        return df

    if len(df) <= MAX_VISUALIZATION_ROWS:
        return df

    print(
        f"\n📊 Large dataset detected."
        f"\n   Using {MAX_VISUALIZATION_ROWS:,} rows "
        f"for visualization."
    )

    return df.sample(
        n=MAX_VISUALIZATION_ROWS,
        random_state=42
    )


def generate_missing_value_chart(df):
    """
    Generate a bar chart showing missing values
    for each column.
    """

    os.makedirs("reports/images", exist_ok=True)

    if df is None or df.empty:
        print("\n⚠️ No data available for missing-value chart.")
        return

    missing = df.isnull().sum()

    plt.figure(figsize=(10, 5))

    missing.plot(kind="bar")

    plt.title("Missing Values per Column")
    plt.xlabel("Columns")
    plt.ylabel("Missing Values")

    plt.tight_layout()

    plt.savefig(
        "reports/images/missing_values.png"
    )

    plt.close()

    print("\n✅ Missing-value chart generated.")


def generate_distribution_chart(df):
    """
    Generate distribution histograms for numeric columns.
    """

    os.makedirs("reports/images", exist_ok=True)

    if df is None or df.empty:
        print("\n⚠️ No data available for distribution chart.")
        return

    sample_df = get_visualization_sample(df)

    numeric = sample_df.select_dtypes(
        include="number"
    )

    if numeric.empty:
        print(
            "\n⚠️ No numeric columns available "
            "for distribution chart."
        )
        return

    numeric.hist(figsize=(12, 8))

    plt.tight_layout()

    plt.savefig(
        "reports/images/distribution.png"
    )

    plt.close()

    print("\n✅ Distribution chart generated.")


def generate_correlation_heatmap(df):
    """
    Generate a correlation heatmap for numeric columns.
    """

    os.makedirs("reports/images", exist_ok=True)

    if df is None or df.empty:
        print("\n⚠️ No data available for correlation heatmap.")
        return

    sample_df = get_visualization_sample(df)

    numeric_df = sample_df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:
        print(
            "\n⚠️ Not enough numeric columns "
            "for correlation heatmap."
        )
        return

    correlation = numeric_df.corr()

    plt.figure(figsize=(10, 8))

    plt.imshow(
        correlation,
        interpolation="nearest"
    )

    plt.colorbar()

    plt.xticks(
        range(len(correlation.columns)),
        correlation.columns,
        rotation=45,
        ha="right"
    )

    plt.yticks(
        range(len(correlation.columns)),
        correlation.columns
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(
        "reports/images/correlation_heatmap.png"
    )

    plt.close()

    print("\n✅ Correlation heatmap generated.")


def generate_boxplot(df):
    """
    Generate box plots for numeric columns
    to help identify potential outliers.
    """

    os.makedirs("reports/images", exist_ok=True)

    if df is None or df.empty:
        print("\n⚠️ No data available for boxplot.")
        return

    sample_df = get_visualization_sample(df)

    numeric_df = sample_df.select_dtypes(
        include="number"
    )

    if numeric_df.empty:
        print(
            "\n⚠️ No numeric columns available "
            "for boxplot."
        )
        return

    plt.figure(figsize=(12, 6))

    numeric_df.boxplot()

    plt.title("Outlier Detection - Box Plot")
    plt.xlabel("Features")
    plt.ylabel("Values")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "reports/images/boxplot.png"
    )

    plt.close()

    print("\n✅ Boxplot generated.")