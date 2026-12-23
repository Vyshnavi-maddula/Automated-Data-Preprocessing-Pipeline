import os
import pandas as pd

from src.logger import logger


def load_dataset(file_path):
    """
    Load a CSV dataset safely.

    Checks:
    - File existence
    - File extension
    - Empty dataset
    - Invalid CSV format
    - Permission errors
    """

    try:

        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError

        # Check file extension
        if not file_path.lower().endswith(".csv"):
            raise ValueError(
                "Only CSV files are supported."
            )

        # Read dataset
        df = pd.read_csv(file_path)

        # Check if dataset is empty
        if df.empty:
            raise ValueError(
                "Dataset is empty."
            )

        print("\n✅ Dataset Loaded Successfully!")

        logger.info(
            f"Dataset loaded successfully: "
            f"{file_path}"
        )

        return df

    except FileNotFoundError:

        print("\n❌ Error: File not found.")

        logger.error(
            f"File not found: {file_path}"
        )

        return None

    except pd.errors.EmptyDataError:

        print("\n❌ Error: The file is empty.")

        logger.error(
            f"Empty CSV file: {file_path}"
        )

        return None

    except pd.errors.ParserError:

        print("\n❌ Error: Invalid CSV format.")

        logger.error(
            f"Invalid CSV format: {file_path}"
        )

        return None

    except PermissionError:

        print("\n❌ Error: Permission denied.")

        logger.error(
            f"Permission denied: {file_path}"
        )

        return None

    except ValueError as e:

        print(f"\n❌ {e}")

        logger.error(
            f"Dataset validation error: {e}"
        )

        return None

    except Exception as e:

        print(
            f"\n❌ Unexpected Error: {e}"
        )

        logger.exception(
            f"Unexpected error while loading dataset: {file_path}"
        )

        return None