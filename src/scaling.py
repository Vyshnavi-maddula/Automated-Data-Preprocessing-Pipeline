import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler

from config.settings import SCALING_METHOD


def get_numeric_columns(df):
    """
    Return all numerical columns in the dataset.
    """

    return df.select_dtypes(
        include=["number"]
    ).columns


def scale_data(df):
    """
    Scale numerical columns using the configured
    scaling method.

    Supported methods:
    - StandardScaler
    - MinMaxScaler
    """

    print(
        "\n========== SCALING ==========\n"
    )

    if df is None or df.empty:

        print(
            "⚠️ Dataset is empty. "
            "Nothing to scale."
        )

        return df

    # Work on a copy so the cleaned dataset
    # remains unchanged.
    df = df.copy()

    numeric_columns = get_numeric_columns(df)

    if len(numeric_columns) == 0:

        print(
            "✔ No numeric columns found. "
            "Scaling skipped."
        )

        return df

    if SCALING_METHOD == "StandardScaler":

        scaler = StandardScaler()

    elif SCALING_METHOD == "MinMaxScaler":

        scaler = MinMaxScaler()

    else:

        print(
            f"⚠️ Unknown scaling method: "
            f"{SCALING_METHOD}"
        )

        print(
            "ℹ️ Scaling skipped."
        )

        return df

    df[numeric_columns] = scaler.fit_transform(
        df[numeric_columns]
    )

    print(
        f"✔ Scaling Applied: "
        f"{SCALING_METHOD}"
    )

    print(
        f"✔ Numerical Columns Scaled: "
        f"{len(numeric_columns):,}"
    )

    return df