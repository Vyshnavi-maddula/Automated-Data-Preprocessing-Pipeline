def check_empty_dataset(df):
    """
    Check whether the dataset exists and contains data.
    """

    if df is None:
        raise ValueError(
            "Dataset could not be loaded."
        )

    if df.empty:
        raise ValueError(
            "The dataset is empty. "
            "Please upload a CSV containing data."
        )

    print("✔ Dataset is not empty.")


def check_no_columns(df):
    """
    Check whether the dataset contains columns.
    """

    if len(df.columns) == 0:
        raise ValueError(
            "The dataset contains no columns."
        )

    print(
        f"✔ Dataset contains "
        f"{len(df.columns):,} columns."
    )


def check_duplicate_columns(df):
    """
    Check for duplicate column names.
    """

    duplicate_columns = df.columns[
        df.columns.duplicated()
    ]

    if len(duplicate_columns) > 0:

        print("\n⚠️ Duplicate column names found:")

        for column in duplicate_columns:
            print(f"   • {column}")

        print(
            "⚠️ Please review these columns "
            "before further processing."
        )

    else:
        print("✔ No duplicate column names.")


def check_empty_rows(df):
    """
    Check for completely empty rows.
    """

    empty_rows = df.isnull().all(axis=1).sum()

    if empty_rows > 0:

        print(
            f"⚠️ Completely empty rows: "
            f"{empty_rows:,}"
        )

    else:

        print(
            "✔ No completely empty rows."
        )


def check_empty_columns(df):
    """
    Check for completely empty columns.
    """

    empty_columns = df.columns[
        df.isnull().all()
    ]

    if len(empty_columns) > 0:

        print("\n⚠️ Completely empty columns:")

        for column in empty_columns:
            print(f"   • {column}")

    else:

        print(
            "✔ No completely empty columns."
        )


def check_column_names(df):
    """
    Check for blank column names.
    """

    invalid_columns = []

    for column in df.columns:

        if str(column).strip() == "":
            invalid_columns.append(column)

    if invalid_columns:

        print("\n⚠️ Empty column names found:")

        for column in invalid_columns:
            print(f"   • {column}")

    else:

        print(
            "✔ Column names are valid."
        )


def check_constant_columns(df):
    """
    Check for columns containing only one unique value.
    """

    constant_columns = []

    for column in df.columns:

        unique_count = df[column].nunique(
            dropna=False
        )

        if unique_count <= 1:
            constant_columns.append(column)

    if constant_columns:

        print(
            "\n⚠️ Constant-value columns found:"
        )

        for column in constant_columns:

            value = df[column].iloc[0]

            print(
                f"   • {column} "
                f"(value: {value})"
            )

        print(
            "ℹ️ Constant columns may provide "
            "little value for machine learning."
        )

    else:

        print(
            "✔ No constant-value columns."
        )


def check_data_types(df):
    """
    Display the data types used by the dataset.
    """

    print("\n🔤 Data Types:")

    for column in df.columns:

        print(
            f"   • {column}: "
            f"{df[column].dtype}"
        )


def dataset_memory(df):
    """
    Calculate and display dataset memory usage.
    """

    memory_bytes = (
        df.memory_usage(deep=True).sum()
    )

    memory_mb = (
        memory_bytes / (1024 * 1024)
    )

    print(
        f"\n✔ Memory Usage: "
        f"{memory_mb:.2f} MB"
    )


def validate_dataset(df):
    """
    Perform complete dataset validation.
    """

    print(
        "\n========== DATASET VALIDATION =========="
    )

    check_empty_dataset(df)

    check_no_columns(df)

    check_duplicate_columns(df)

    check_empty_rows(df)

    check_empty_columns(df)

    check_column_names(df)

    check_constant_columns(df)

    check_data_types(df)

    dataset_memory(df)

    print(
        "\n========== VALIDATION COMPLETE ==========\n"
    )