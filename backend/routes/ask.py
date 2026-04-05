
from flask import Blueprint, request, jsonify
from services.rag_service import ask_question

ask_bp = Blueprint("ask", __name__)

@ask_bp.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question")

    answer = ask_question(question)

    return jsonify({"answer":answer})
