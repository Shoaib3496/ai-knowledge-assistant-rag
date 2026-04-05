
from flask import Blueprint, request, jsonify
from services.document_service import process_document

upload_bp = Blueprint("upload", __name__)

@upload_bp.route("/upload", methods=["POST"])
def upload_document():
    file = request.files.get("file")
    if not file:
        return jsonify({"error":"No file uploaded"}),400

    process_document(file)
    return jsonify({"message":"Document processed"})
