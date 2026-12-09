from flask import Flask, request, jsonify, Blueprint
from markitdown import MarkItDown
import os
import tempfile

app = Flask(__name__)

md = MarkItDown()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


# The Helm chart routes /api/* to the backend service and the frontend is
# configured with REACT_APP_API_URL=/api (values.yaml: config.backendUrl), so
# the conversion endpoint must also be reachable under the /api prefix —
# otherwise production requests to /api/convert 404. Registering the same
# views under the blueprint keeps the root-level routes (and the dev default
# http://localhost:8080) working unchanged. See issue #3.
api = Blueprint("api", __name__, url_prefix="/api")


@api.route("/health", methods=["GET"])
def api_health():
    return health()


@api.route("/convert", methods=["POST"])
def api_convert():
    return convert()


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
            delete=False, suffix=".tmp"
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

app.register_blueprint(api)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
