from config.settings import IQR_MULTIPLIER


def calculate_iqr_bounds(series):
    """
    Calculate lower and upper bounds using
    the Interquartile Range (IQR) method.

    Values outside these bounds are considered
    potential outliers.
    """

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower_bound = (
        q1 - (IQR_MULTIPLIER * iqr)
    )

    upper_bound = (
        q3 + (IQR_MULTIPLIER * iqr)
    )

    return lower_bound, upper_bound


def detect_outliers(df):
    """
    Detect potential outliers in every
    numerical column using the IQR method.

    Returns:
        Dictionary containing the number of
        potential outliers in each column.
    """

    report = {}

    if df is None or df.empty:

        print(
            "⚠️ Dataset is empty. "
            "Outlier detection skipped."
        )

        return report

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns

    if len(numeric_columns) == 0:

        print(
            "✔ No numeric columns found. "
            "Outlier detection skipped."
        )

        return report

    for col in numeric_columns:

        lower_bound, upper_bound = (
            calculate_iqr_bounds(df[col])
        )

        outliers = (
            (df[col] < lower_bound)
            | (df[col] > upper_bound)
        ).sum()

        report[col] = int(outliers)

    return report


def outlier_summary(report):
    """
    Display the outlier count for each
    numerical column and the total count.
    """

    print(
        "\n========== OUTLIER REPORT ==========\n"
    )

    if not report:

        print(
            "✔ No numerical columns available "
            "for outlier detection."
        )

        return

    total = 0

    for column, count in report.items():

        print(
            f"{column} : {count:,}"
        )

        total += count

    print(
        "\n--------------------------------"
    )

    print(
        f"Total Potential Outliers : "
        f"{total:,}"
    )