import os


def save_dataset(df, file_path):
    """
    Save the dataset to a CSV file.

    The output directory is created automatically
    if it does not already exist.
    """

    try:

        # Create output directory if needed
        directory = os.path.dirname(file_path)

        if directory:
            os.makedirs(
                directory,
                exist_ok=True
            )

        # Save dataset
        df.to_csv(
            file_path,
            index=False
        )

        print(
            f"\n✅ Dataset saved successfully to: "
            f"{file_path}"
        )

        return True

    except PermissionError:

        print(
            f"\n❌ Permission denied while saving: "
            f"{file_path}"
        )

        return False

    except Exception as e:

        print(
            f"\n❌ Error while saving dataset: "
            f"{e}"
        )

        return False