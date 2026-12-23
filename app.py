from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
import os

from main import run_pipeline


# --------------------------------------------------
# FLASK APPLICATION
# --------------------------------------------------

app = Flask(__name__)


# --------------------------------------------------
# FOLDERS
# --------------------------------------------------

UPLOAD_FOLDER = "data/raw"
PROCESSED_FOLDER = "data/processed"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# --------------------------------------------------
# UPLOAD AND PROCESS DATASET
# --------------------------------------------------

@app.route("/upload", methods=["POST"])
def upload_file():

    # Get uploaded file
    file = request.files.get("file")

    # Check whether a file was uploaded
    if file is None:
        return """
        <h1>❌ No File Uploaded</h1>
        <p>Please select a CSV file and try again.</p>
        <a href="/">⬅️ Go Back</a>
        """

    # Check filename
    if file.filename == "":
        return """
        <h1>❌ No File Selected</h1>
        <p>Please select a CSV file.</p>
        <a href="/">⬅️ Go Back</a>
        """

    # Check file extension
    if not file.filename.lower().endswith(".csv"):
        return """
        <h1>❌ Invalid File</h1>
        <p>Only CSV files are supported.</p>
        <a href="/">⬅️ Go Back</a>
        """

    # Secure the filename
    filename = secure_filename(file.filename)

    # Make sure filename is not empty after securing
    if not filename:
        return """
        <h1>❌ Invalid Filename</h1>
        <p>Please upload a CSV file with a valid filename.</p>
        <a href="/">⬅️ Go Back</a>
        """

    # Create complete file path
    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    try:

        # --------------------------------------------------
        # SAVE ORIGINAL DATASET
        # --------------------------------------------------

        file.save(file_path)

        print(f"\n✅ Uploaded: {filename}")
        print(f"📁 Saved to: {file_path}")

        # --------------------------------------------------
        # RUN PREPROCESSING PIPELINE
        # --------------------------------------------------

        print("\n🚀 Starting preprocessing...")

        score = run_pipeline(file_path)

        # Pipeline returned failure
        if score is None:

            print("❌ Pipeline returned no score.")

            return """
            <!DOCTYPE html>
            <html>

            <head>
                <title>Processing Failed</title>

                <link rel="stylesheet"
                      href="/static/style.css">
            </head>

            <body>

                <div class="container">

                    <div class="card">

                        <h1>❌ Processing Failed</h1>

                        <p>
                            The dataset could not be processed.
                        </p>

                        <p>
                            Please check your CSV file and try again.
                        </p>

                        <br>

                        <a href="/" class="back-btn">
                            ⬅️ Upload Another Dataset
                        </a>

                    </div>

                </div>

            </body>

            </html>
            """

        # --------------------------------------------------
        # SUCCESS
        # --------------------------------------------------

        print("\n🎉 Dataset processed successfully!")
        print(f"⭐ Data Quality Score: {score}/100")

        return render_template(
            "result.html",
            filename=filename,
            score=score
        )

    except Exception as e:

        # --------------------------------------------------
        # ERROR HANDLING
        # --------------------------------------------------

        print("\n❌ PIPELINE ERROR")
        print(f"Error: {e}")

        return """
        <!DOCTYPE html>
        <html>

        <head>
            <title>Processing Failed</title>

            <link rel="stylesheet"
                  href="/static/style.css">
        </head>

        <body>

            <div class="container">

                <div class="card">

                    <h1>❌ Processing Failed</h1>

                    <p>
                        We could not process the uploaded dataset.
                    </p>

                    <p>
                        Please make sure the CSV file is valid
                        and try again.
                    </p>

                    <br>

                    <a href="/" class="back-btn">
                        ⬅️ Upload Another Dataset
                    </a>

                </div>

            </div>

        </body>

        </html>
        """


# --------------------------------------------------
# DOWNLOAD CLEANED DATASET
# --------------------------------------------------

@app.route("/download")
def download_file():

    cleaned_file = os.path.join(
        PROCESSED_FOLDER,
        "cleaned_data.csv"
    )

    if not os.path.exists(cleaned_file):

        return """
        <h1>❌ Cleaned Dataset Not Found</h1>
        <p>Please process a dataset first.</p>
        <a href="/">⬅️ Go Back</a>
        """

    return send_file(
        cleaned_file,
        as_attachment=True,
        download_name="cleaned_data.csv"
    )


# --------------------------------------------------
# DOWNLOAD ML-READY DATASET
# --------------------------------------------------

@app.route("/download-transformed")
def download_transformed_file():

    transformed_file = os.path.join(
        PROCESSED_FOLDER,
        "transformed_data.csv"
    )

    if not os.path.exists(transformed_file):

        return """
        <h1>❌ ML-Ready Dataset Not Found</h1>
        <p>Please process a dataset first.</p>
        <a href="/">⬅️ Go Back</a>
        """

    return send_file(
        transformed_file,
        as_attachment=True,
        download_name="transformed_data.csv"
    )


# --------------------------------------------------
# APPLICATION START
# --------------------------------------------------

if __name__ == "__main__":

    print("🚀 Starting Flask...")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False,
        use_reloader=False
    )