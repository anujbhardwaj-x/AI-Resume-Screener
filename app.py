from flask import Flask, render_template, request
import os
from resume_parser import parse_resume

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

candidates = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)
            data = parse_resume(filepath)
            candidates.append(data)
    return render_template("index.html", candidates=candidates)

if __name__ == "__main__":
    app.run(debug=True)
