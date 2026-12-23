import pandas as pd
from config.settings import MISSING_VALUE_THRESHOLD


def remove_duplicates(df):
    """
    Remove duplicate rows from the dataset.
    """

    if df is None or df.empty:
        print("⚠️ Dataset is empty. No duplicates to remove.")
        return df

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    removed = before - after

    print(f"Removed {removed:,} duplicate rows.")

    return df


def handle_missing_values(df):
    """
    Handle missing values in the dataset.

    Steps:
    1. Remove completely empty rows.
    2. Drop columns exceeding the missing-value threshold.
    3. Fill numeric columns using the median.
    4. Fill categorical columns using the mode.
    """

    print("\n========== MISSING VALUE HANDLING ==========")

    if df is None or df.empty:
        print("⚠️ Dataset is empty. Nothing to clean.")
        return df

    # --------------------------------------------------
    # Step 1: Remove completely empty rows
    # --------------------------------------------------

    empty_rows = int(
        df.isnull().all(axis=1).sum()
    )

    if empty_rows > 0:

        df = df.dropna(how="all")

        print(
            f"🗑️ Removed {empty_rows:,} completely empty rows."
        )

    else:

        print("✔ No completely empty rows found.")

    # Check whether data remains
    if df.empty:
        print(
            "⚠️ No data remains after removing "
            "completely empty rows."
        )
        return df

    # --------------------------------------------------
    # Step 2: Calculate missing percentage
    # --------------------------------------------------

    missing_percentage = (
        df.isnull().mean() * 100
    )

    # --------------------------------------------------
    # Step 3: Drop columns with too many missing values
    # --------------------------------------------------

    columns_to_drop = missing_percentage[
        missing_percentage > MISSING_VALUE_THRESHOLD
    ].index.tolist()

    if columns_to_drop:

        print(
            "\n🗑️ Dropping columns with excessive "
            "missing values:"
        )

        for column in columns_to_drop:

            percentage = missing_percentage[column]

            print(
                f"   • {column}: "
                f"{percentage:.2f}% missing"
            )

        df = df.drop(
            columns=columns_to_drop
        )

    else:

        print(
            f"\n✔ No columns exceed the "
            f"{MISSING_VALUE_THRESHOLD}% "
            f"missing-value threshold."
        )

    # Check whether columns remain
    if df.shape[1] == 0:
        print(
            "⚠️ No columns remain after removing "
            "columns with excessive missing values."
        )
        return df

    # --------------------------------------------------
    # Step 4: Fill numeric columns
    # --------------------------------------------------

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns

    for col in numeric_columns:

        missing_count = int(
            df[col].isnull().sum()
        )

        if missing_count > 0:

            median_value = df[col].median()

            if pd.notna(median_value):

                df[col] = df[col].fillna(
                    median_value
                )

                print(
                    f"🔢 Filled {missing_count:,} "
                    f"missing values in '{col}' "
                    f"using median."
                )

            else:

                print(
                    f"⚠️ Could not calculate "
                    f"median for '{col}'."
                )

    # --------------------------------------------------
    # Step 5: Fill categorical columns
    # --------------------------------------------------

    categorical_columns = df.select_dtypes(
        include=[
            "object",
            "category",
            "string"
        ]
    ).columns

    for col in categorical_columns:

        missing_count = int(
            df[col].isnull().sum()
        )

        if missing_count > 0:

            mode = df[col].mode()

            if not mode.empty:

                mode_value = mode.iloc[0]

                df[col] = df[col].fillna(
                    mode_value
                )

                print(
                    f"🔤 Filled {missing_count:,} "
                    f"missing values in '{col}' "
                    f"using mode."
                )

            else:

                print(
                    f"⚠️ Could not determine "
                    f"mode for '{col}'."
                )

    print(
        "\n========== MISSING VALUE HANDLING COMPLETE =========="
    )

    return df