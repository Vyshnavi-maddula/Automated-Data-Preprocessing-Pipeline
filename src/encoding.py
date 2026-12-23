import pandas as pd


def get_categorical_columns(df):
    """
    Return all categorical columns in the dataset.

    Supported categorical data types:
    - object
    - category
    - string
    """

    return df.select_dtypes(
        include=["object", "category", "string"]
    ).columns


def label_encode_binary(df):
    """
    Label encode categorical columns
    containing exactly two unique values.

    The two categories are mapped to 0 and 1.
    """

    categorical_columns = get_categorical_columns(df)

    for col in categorical_columns:

        unique_values = (
            df[col]
            .dropna()
            .unique()
        )

        if len(unique_values) == 2:

            mapping = {
                unique_values[0]: 0,
                unique_values[1]: 1
            }

            df[col] = df[col].map(mapping)

            print(
                f"✔ Label Encoded: {col}"
            )

    return df


def one_hot_encode(df):
    """
    One-hot encode categorical columns
    containing more than two unique values.
    """

    categorical_columns = get_categorical_columns(df)

    columns_to_encode = []

    for col in categorical_columns:

        unique_count = (
            df[col]
            .nunique(dropna=True)
        )

        if unique_count > 2:
            columns_to_encode.append(col)

    if columns_to_encode:

        df = pd.get_dummies(
            df,
            columns=columns_to_encode,
            drop_first=True
        )

        print(
            "✔ One-Hot Encoded:",
            columns_to_encode
        )

    else:

        print(
            "✔ No multi-category columns "
            "require one-hot encoding."
        )

    return df


def encode_data(df):
    """
    Automatically encode categorical data.

    Binary categorical columns are label encoded.
    Categorical columns with more than two unique
    values are one-hot encoded.
    """

    print(
        "\n========== ENCODING ==========\n"
    )

    if df is None or df.empty:

        print(
            "⚠️ Dataset is empty. "
            "Nothing to encode."
        )

        return df

    # Work on a copy so that the cleaned
    # dataset remains unchanged.
    df = df.copy()

    df = label_encode_binary(df)

    df = one_hot_encode(df)

    print(
        "\n========== ENCODING COMPLETE ==========\n"
    )

    return df