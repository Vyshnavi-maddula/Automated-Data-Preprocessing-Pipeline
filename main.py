import os
import time

from src.logger import logger
from src.load_data import load_dataset
from src.inspect_data import inspect_dataset
from src.clean_data import (
    remove_duplicates,
    handle_missing_values,
)
from src.save_data import save_dataset
from src.validate_data import validate_dataset
from src.outlier_detection import (
    detect_outliers,
    outlier_summary,
)
from src.encoding import encode_data
from src.scaling import scale_data
from src.data_quality import calculate_quality_score
from src.report_generator import generate_report
from src.visualization import (
    generate_missing_value_chart,
    generate_distribution_chart,
    generate_correlation_heatmap,
    generate_boxplot,
)


# --------------------------------------------------
# PIPELINE
# --------------------------------------------------

def run_pipeline(file_path):

    print("\n" + "=" * 50)
    print("🚀 STARTING DATA PREPROCESSING PIPELINE")
    print("=" * 50)

    start_time = time.time()

    # --------------------------------------------------
    # 1. LOAD DATASET
    # --------------------------------------------------

    print("\n📥 Loading dataset...")

    df = load_dataset(file_path)

    if df is None:
        print("❌ Dataset loading failed.")
        return None

    logger.info("Dataset Loaded Successfully")

    print(
        f"✅ Dataset loaded: "
        f"{df.shape[0]:,} rows × {df.shape[1]:,} columns"
    )

    # Preserve original dataset for reporting
    original_df = df.copy()

    # --------------------------------------------------
    # 2. VALIDATE DATASET
    # --------------------------------------------------

    print("\n🔍 Validating dataset...")

    validate_dataset(df)

    logger.info("Dataset Validation Completed")

    # --------------------------------------------------
    # 3. ORIGINAL DATA QUALITY SCORE
    # --------------------------------------------------

    print("\n⭐ Calculating original data quality score...")

    score = calculate_quality_score(df)

    print(
        f"⭐ Original Data Quality Score: {score}/100"
    )

    logger.info(
        f"Original Data Quality Score: {score}/100"
    )

    # --------------------------------------------------
    # 4. INITIAL INSPECTION
    # --------------------------------------------------

    print("\n🔎 Inspecting dataset...")

    inspect_dataset(df)

    # --------------------------------------------------
    # 5. REMOVE DUPLICATES
    # --------------------------------------------------

    print("\n🗑️ Removing duplicate rows...")

    before_duplicates = len(df)

    df = remove_duplicates(df)

    removed_duplicates = (
        before_duplicates - len(df)
    )

    print(
        f"✅ Removed {removed_duplicates:,} "
        f"duplicate rows."
    )

    logger.info(
        f"Duplicate Rows Removed: "
        f"{removed_duplicates:,}"
    )

    # --------------------------------------------------
    # 6. HANDLE MISSING VALUES
    # --------------------------------------------------

    print("\n🩹 Handling missing values...")

    df = handle_missing_values(df)

    logger.info("Missing Values Handled")

    # --------------------------------------------------
    # 7. INSPECT CLEANED DATA
    # --------------------------------------------------

    print("\n🔎 Inspecting cleaned dataset...")

    inspect_dataset(df)

    # --------------------------------------------------
    # 8. OUTLIER DETECTION
    # --------------------------------------------------

    print("\n📦 Detecting outliers...")

    report = detect_outliers(df)

    outlier_summary(report)

    logger.info("Outlier Detection Completed")

    # --------------------------------------------------
    # 9. SAVE CLEANED DATASET
    # --------------------------------------------------

    cleaned_path = os.path.join(
        "data",
        "processed",
        "cleaned_data.csv"
    )

    save_dataset(
        df,
        cleaned_path
    )

    print(
        f"\n🧹 Cleaned dataset saved to:"
        f"\n{cleaned_path}"
    )

    # --------------------------------------------------
    # 10. GENERATE VISUALIZATIONS
    # --------------------------------------------------

    print("\n📊 Generating visualizations...")

    generate_missing_value_chart(df)

    generate_distribution_chart(df)

    generate_correlation_heatmap(df)

    generate_boxplot(df)

    logger.info(
        "Data Visualizations Generated"
    )

    # --------------------------------------------------
    # 11. GENERATE HTML REPORT
    # --------------------------------------------------

    print("\n📄 Generating HTML report...")

    generate_report(
        df,
        score,
        original_df=original_df
    )

    logger.info(
        "HTML Report Generated"
    )

    # --------------------------------------------------
    # 12. ENCODE DATA
    # --------------------------------------------------

    print("\n🔤 Encoding categorical data...")

    transformed_df = encode_data(df)

    logger.info(
        "Categorical Encoding Completed"
    )

    # --------------------------------------------------
    # 13. SCALE DATA
    # --------------------------------------------------

    print("\n📏 Scaling numerical features...")

    transformed_df = scale_data(
        transformed_df
    )

    logger.info(
        "Feature Scaling Completed"
    )

    # --------------------------------------------------
    # 14. SAVE ML-READY DATASET
    # --------------------------------------------------

    transformed_path = os.path.join(
        "data",
        "processed",
        "transformed_data.csv"
    )

    save_dataset(
        transformed_df,
        transformed_path
    )

    print(
        f"\n🤖 ML-ready dataset saved to:"
        f"\n{transformed_path}"
    )

    # --------------------------------------------------
    # EXECUTION TIME
    # --------------------------------------------------

    end_time = time.time()

    execution_time = (
        end_time - start_time
    )

    print(
        f"\n⏱️ Execution Time: "
        f"{execution_time:.2f} seconds"
    )

    # --------------------------------------------------
    # PIPELINE COMPLETE
    # --------------------------------------------------

    print("\n" + "=" * 50)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 50)

    return score


# --------------------------------------------------
# COMMAND-LINE EXECUTION
# --------------------------------------------------

def main():

    print("=" * 50)
    print("      DATA PREPROCESSING PIPELINE")
    print("=" * 50)

    file_path = input(
        "\nEnter the path of the CSV file: "
    ).strip()

    # --------------------------------------------------
    # FILE VALIDATION
    # --------------------------------------------------

    if not os.path.exists(file_path):

        print(
            "\n❌ File not found!"
        )

        return

    if not file_path.lower().endswith(".csv"):

        print(
            "\n❌ Please provide a CSV file."
        )

        return

    # --------------------------------------------------
    # RUN PIPELINE
    # --------------------------------------------------

    score = run_pipeline(
        file_path
    )

    if score is None:

        print(
            "\n❌ Pipeline failed."
        )

        return

    print(
        f"\n⭐ Final Data Quality Score: "
        f"{score}/100"
    )


# --------------------------------------------------
# PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    main()