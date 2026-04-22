from flask import Blueprint, request, jsonify
from app.rag import search, generate_answer

main = Blueprint("main", __name__)

@main.route("/query", methods=["POST"])
def query():
    data = request.json
    query = data.get("query", "")

    if not query:
        return jsonify({"error": "Query is empty"}), 400

    results = search(query)
    answer = generate_answer(query, results)

    return jsonify({
        "query": query,
        "answer": answer
    })