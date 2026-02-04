from flask import Flask, render_template, request
from downloader import download_images
import os
from tkinter import filedialog, Tk

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        excel = request.files.get("excel")

        if not excel:
            message = "Please upload an Excel file."
            return render_template("index.html", message=message)

        temp_path = "uploaded.xlsx"
        excel.save(temp_path)

        try:
            root = Tk()
            root.withdraw()
            root.attributes('-topmost', True)

            folder = filedialog.askdirectory(title="Select Folder to Download Images")

            root.destroy()

            if not folder:
                message = "No folder selected."
                return render_template("index.html", message=message)

            count = download_images(temp_path, folder)

            message = f"{count} images downloaded successfully to:\n{folder}"

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
