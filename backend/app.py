from flask import Flask, request, jsonify
from markitdown import MarkItDown
import os
import tempfile

app = Flask(__name__)

md = MarkItDown()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/convert", methods=["POST"])
def convert():
    """
    Convert an uploaded file to Markdown.

    The uploaded file is saved to a temporary file on disk, and the file path
    is passed to markitdown's convert() method. This is necessary because
    markitdown expects a file path (not raw bytes) for proper handling of
    certain file formats (e.g., images embedded in documents). The temporary
    file is cleaned up after conversion.
    """
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=file.filename
        ) as tmp_file:
            file.save(tmp_file.name)
            tmp_file_path = tmp_file.name

        try:
            result = md.convert(tmp_file_path)
            return jsonify({"markdown": result.text_content}), 200
        finally:
            os.unlink(tmp_file_path)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
