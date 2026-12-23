import os


def generate_report(
    df,
    score,
    output_path="reports/report.html",
    original_df=None
):
    """
    Generate an HTML data preprocessing report.

    Parameters:
    df : pandas.DataFrame
        Cleaned dataset.
    score : float
        Data quality score calculated from the original dataset.
    output_path : str
        Location where the HTML report will be saved.
    original_df : pandas.DataFrame, optional
        Original dataset before cleaning.
    """

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    # --------------------------------------------------
    # Use original dataset for quality metrics
    # --------------------------------------------------

    if original_df is not None:
        quality_df = original_df
    else:
        quality_df = df

    original_rows = quality_df.shape[0]
    original_columns = quality_df.shape[1]

    original_missing_values = int(
        quality_df.isnull().sum().sum()
    )

    original_duplicate_rows = int(
        quality_df.duplicated().sum()
    )

    # --------------------------------------------------
    # Cleaned dataset information
    # --------------------------------------------------

    cleaned_rows = df.shape[0]
    cleaned_columns = df.shape[1]

    remaining_missing_values = int(
        df.isnull().sum().sum()
    )

    remaining_duplicate_rows = int(
        df.duplicated().sum()
    )

    # --------------------------------------------------
    # Dataset preview
    # --------------------------------------------------

    preview = df.head(10).to_html(
        index=False,
        classes="data-table"
    )

    # --------------------------------------------------
    # Data types
    # --------------------------------------------------

    data_types = (
        df.dtypes
        .reset_index()
        .rename(
            columns={
                "index": "Column",
                0: "Data Type"
            }
        )
        .to_html(
            index=False,
            classes="data-table"
        )
    )

    # --------------------------------------------------
    # Missing values by column
    # --------------------------------------------------

    missing_table = (
        df.isnull()
        .sum()
        .reset_index()
        .rename(
            columns={
                "index": "Column",
                0: "Remaining Missing Values"
            }
        )
        .to_html(
            index=False,
            classes="data-table"
        )
    )

    # --------------------------------------------------
    # Statistical summary
    # --------------------------------------------------

    try:

        statistics = (
            df.describe(include="all")
            .fillna("")
            .to_html(
                classes="data-table"
            )
        )

    except Exception:

        statistics = """
        <p>
            Statistical summary could not be generated
            for this dataset.
        </p>
        """

    # --------------------------------------------------
    # Charts
    # --------------------------------------------------

    chart_folder = "reports/images"

    missing_chart = os.path.exists(
        os.path.join(
            chart_folder,
            "missing_values.png"
        )
    )

    distribution_chart = os.path.exists(
        os.path.join(
            chart_folder,
            "distribution.png"
        )
    )

    correlation_chart = os.path.exists(
        os.path.join(
            chart_folder,
            "correlation_heatmap.png"
        )
    )

    boxplot_chart = os.path.exists(
        os.path.join(
            chart_folder,
            "boxplot.png"
        )
    )

    charts_html = ""

    if missing_chart:

        charts_html += """
        <div class="section">
            <h2>🩹 Missing Value Analysis</h2>
            <img
                src="images/missing_values.png"
                alt="Missing Value Chart"
            >
        </div>
        """

    if distribution_chart:

        charts_html += """
        <div class="section">
            <h2>📈 Distribution Analysis</h2>
            <img
                src="images/distribution.png"
                alt="Distribution Chart"
            >
        </div>
        """

    if correlation_chart:

        charts_html += """
        <div class="section">
            <h2>🔥 Correlation Analysis</h2>
            <img
                src="images/correlation_heatmap.png"
                alt="Correlation Heatmap"
            >
        </div>
        """

    if boxplot_chart:

        charts_html += """
        <div class="section">
            <h2>📦 Outlier Analysis</h2>
            <img
                src="images/boxplot.png"
                alt="Outlier Box Plot"
            >
        </div>
        """

    if not charts_html:

        charts_html = """
        <div class="section">
            <h2>📊 Visual Analysis</h2>
            <p>
                No visualizations were available
                for this dataset.
            </p>
        </div>
        """

    # --------------------------------------------------
    # HTML Report
    # --------------------------------------------------

    html_content = f"""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta
    name="viewport"
    content="width=device-width, initial-scale=1.0"
>

<title>Data Preprocessing Report</title>

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    padding: 30px;
    background: #f4f6f9;
    font-family: Arial, Helvetica, sans-serif;
    color: #333;
}}

.container {{
    max-width: 1300px;
    margin: auto;
}}

h1 {{
    text-align: center;
    color: #1565C0;
    margin-bottom: 35px;
}}

h2 {{
    color: #1565C0;
    margin-bottom: 20px;
}}

.cards {{
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 35px;
}}

.card {{
    flex: 1;
    min-width: 200px;
    background: white;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    box-shadow:
        0 3px 10px rgba(0, 0, 0, 0.15);
}}

.card h2 {{
    color: #1976D2;
    font-size: 18px;
    margin-bottom: 10px;
}}

.card p {{
    font-size: 28px;
    font-weight: bold;
    color: #333;
}}

.section {{
    background: white;
    padding: 25px;
    margin-bottom: 30px;
    border-radius: 12px;
    box-shadow:
        0 3px 10px rgba(0, 0, 0, 0.15);
    overflow-x: auto;
}}

.section img {{
    display: block;
    max-width: 100%;
    height: auto;
    margin: auto;
    border-radius: 10px;
}}

.data-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
}}

.data-table th {{
    background: #1976D2;
    color: white;
    padding: 10px;
    text-align: left;
}}

.data-table td {{
    padding: 8px;
    border: 1px solid #ddd;
}}

.data-table tr:nth-child(even) {{
    background: #f9f9f9;
}}

.info {{
    background: #e3f2fd;
    padding: 18px;
    border-radius: 10px;
    margin-bottom: 30px;
}}

.footer {{
    text-align: center;
    margin-top: 40px;
    color: gray;
}}

</style>

</head>

<body>

<div class="container">

<h1>📊 Data Preprocessing Report</h1>

<div class="info">

<strong>ℹ️ Report Overview</strong>

<p>
The quality score and original dataset statistics
represent the dataset before preprocessing.
The preview, remaining missing values, and cleaned
dataset statistics represent the dataset after
preprocessing.
</p>

</div>

<div class="cards">

<div class="card">
<h2>Original Rows</h2>
<p>{original_rows:,}</p>
</div>

<div class="card">
<h2>Original Columns</h2>
<p>{original_columns:,}</p>
</div>

<div class="card">
<h2>Original Missing Values</h2>
<p>{original_missing_values:,}</p>
</div>

<div class="card">
<h2>Original Duplicates</h2>
<p>{original_duplicate_rows:,}</p>
</div>

<div class="card">
<h2>Quality Score</h2>
<p>{score}/100 ⭐</p>
</div>

</div>

<div class="section">

<h2>🧹 Preprocessing Results</h2>

<table class="data-table">

<tr>
<th>Metric</th>
<th>Before Cleaning</th>
<th>After Cleaning</th>
</tr>

<tr>
<td>Total Rows</td>
<td>{original_rows:,}</td>
<td>{cleaned_rows:,}</td>
</tr>

<tr>
<td>Total Columns</td>
<td>{original_columns:,}</td>
<td>{cleaned_columns:,}</td>
</tr>

<tr>
<td>Missing Values</td>
<td>{original_missing_values:,}</td>
<td>{remaining_missing_values:,}</td>
</tr>

<tr>
<td>Duplicate Rows</td>
<td>{original_duplicate_rows:,}</td>
<td>{remaining_duplicate_rows:,}</td>
</tr>

</table>

</div>

{charts_html}

<div class="section">

<h2>📄 Cleaned Dataset Preview</h2>

{preview}

</div>

<div class="section">

<h2>🔤 Data Types</h2>

{data_types}

</div>

<div class="section">

<h2>❗ Remaining Missing Values by Column</h2>

{missing_table}

</div>

<div class="section">

<h2>📈 Statistical Summary</h2>

{statistics}

</div>

<div class="footer">

<hr>

<h3>
Generated Automatically by the Data Preprocessing Pipeline
</h3>

<p>
Python • Pandas • Matplotlib • Flask
</p>

</div>

</div>

</body>

</html>
"""

    # --------------------------------------------------
    # Save report
    # --------------------------------------------------

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html_content)

    print("\n✅ HTML Report Generated Successfully!")
    print(f"📄 Report saved at: {output_path}")