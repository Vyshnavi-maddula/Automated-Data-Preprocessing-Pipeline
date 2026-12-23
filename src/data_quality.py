def calculate_quality_score(df):
    """
    Calculate the data quality score of a dataset.

    The score considers:
    - Missing values
    - Duplicate rows
    - Completely empty rows
    - Completely empty columns

    Empty rows and columns are handled separately so that
    their missing cells are not penalized again as normal
    missing values.

    Score range: 0 to 100.
    """

    if df is None or df.empty:
        return 0.0

    total_rows = df.shape[0]
    total_columns = df.shape[1]

    # If the entire dataset contains only missing values,
    # consider the dataset to have zero quality.
    if df.isnull().all().all():
        return 0.0

    # --------------------------------------------------
    # 1. Identify completely empty rows and columns
    # --------------------------------------------------

    empty_row_mask = df.isnull().all(axis=1)
    empty_column_mask = df.isnull().all(axis=0)

    empty_rows = int(empty_row_mask.sum())
    empty_columns = int(empty_column_mask.sum())

    # --------------------------------------------------
    # 2. Missing value penalty
    # --------------------------------------------------
    # Completely empty rows and columns are removed from
    # this calculation to avoid double-counting them.

    non_empty_rows = df.loc[~empty_row_mask]
    non_empty_data = non_empty_rows.loc[
        :,
        ~empty_column_mask
    ]

    if (
        non_empty_data.shape[0] > 0
        and non_empty_data.shape[1] > 0
    ):
        missing_values = int(
            non_empty_data.isnull().sum().sum()
        )

        usable_cells = (
            non_empty_data.shape[0]
            * non_empty_data.shape[1]
        )

        missing_percentage = (
            missing_values / usable_cells
        ) * 100
    else:
        missing_percentage = 0.0

    # Maximum penalty: 40 points
    missing_penalty = min(
        missing_percentage * 0.4,
        40
    )

    # --------------------------------------------------
    # 3. Duplicate row penalty
    # --------------------------------------------------
    # Completely empty rows are excluded because they
    # are already handled by the empty-row penalty.

    non_empty_rows_for_duplicates = df.loc[
        ~empty_row_mask
    ]

    duplicate_rows = int(
        non_empty_rows_for_duplicates.duplicated().sum()
    )

    if total_rows > 0:
        duplicate_percentage = (
            duplicate_rows / total_rows
        ) * 100
    else:
        duplicate_percentage = 0.0

    # Maximum penalty: 30 points
    duplicate_penalty = min(
        duplicate_percentage * 0.3,
        30
    )

    # --------------------------------------------------
    # 4. Completely empty row penalty
    # --------------------------------------------------

    empty_row_percentage = (
        empty_rows / total_rows
    ) * 100

    # Maximum penalty: 15 points
    empty_row_penalty = min(
        empty_row_percentage * 0.15,
        15
    )

    # --------------------------------------------------
    # 5. Completely empty column penalty
    # --------------------------------------------------

    empty_column_percentage = (
        empty_columns / total_columns
    ) * 100

    # Maximum penalty: 15 points
    empty_column_penalty = min(
        empty_column_percentage * 0.15,
        15
    )

    # --------------------------------------------------
    # 6. Final score
    # --------------------------------------------------

    score = (
        100
        - missing_penalty
        - duplicate_penalty
        - empty_row_penalty
        - empty_column_penalty
    )

    score = max(0.0, min(score, 100.0))

    return round(score, 2)