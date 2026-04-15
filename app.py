from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

from utils.extractor import extract_text
from utils.analyzer import analyze_document

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    risks = ""
    message = ""

    if request.method == "POST":
        file = request.files["file"]

        if file and file.filename != "":
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            file.save(filepath)

            text = extract_text(filepath)

            if not text.strip():
                message = "File has no readable text"
            else:
                summary, risks = analyze_document(text)
        else:
            message = "Please upload a file"

    return render_template("index.html", summary=summary, risks=risks, message=message)


if __name__ == "__main__":
    app.run(debug=True)