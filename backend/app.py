from flask import Flask, request, jsonify, Blueprint
from docling.document_converter import DocumentConverter
import os
import tempfile

app = Flask(__name__)

converter = DocumentConverter()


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

    The uploaded file is saved to a temporary file on disk, preserving the
    original filename's extension so that Docling can detect the correct
    format from the filename (or mimetype hints). The file path is then
    passed to Docling's DocumentConverter.convert(), which parses the
    document and returns a DoclingDocument; its content is exported to
    Markdown via export_to_markdown(). The temporary file is cleaned up
    after conversion.
    """
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        # Preserve the original extension: Docling's format detection keys
        # off it for formats that need it (issues #1/#6).
        extension = os.path.splitext(file.filename)[1] or ".tmp"
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=extension
        ) as tmp_file:
            file.save(tmp_file.name)
            tmp_file_path = tmp_file.name

        try:
            result = converter.convert(tmp_file_path)
            return jsonify({"markdown": result.document.export_to_markdown()}), 200
        finally:
            os.unlink(tmp_file_path)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

app.register_blueprint(api)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
