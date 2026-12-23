def inspect_dataset(df):
    print("=" * 50)
    print("DATASET SUMMARY")
    print("=" * 50)

    print("\nShape of Dataset:")
    print(df.shape)

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())