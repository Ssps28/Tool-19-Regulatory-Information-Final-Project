from flask import Blueprint, request, jsonify
from services.groq_client import call_groq
from services.chroma_client import query_docs

query_bp = Blueprint('query', __name__)

@query_bp.route('/query', methods=['POST'])
def query():
    try:
        data = request.get_json()
        question = data.get('question', '')
        if not question:
            return jsonify({"error": "No question provided"}), 400

        # Get relevant docs from ChromaDB
        context_chunks = query_docs(question)
        context = "\n\n".join(context_chunks) if context_chunks else "No context available."

        prompt = f"""You are a regulatory compliance expert.
Answer the following question using the context provided below.
Always cite which part of the context supports your answer.

Context:
{context}

Question: {question}

Give a clear, professional answer."""

        result = call_groq(prompt, temperature=0.3)
        if not result:
            return jsonify({"answer": "Unable to answer.", "is_fallback": True})

        return jsonify({
            "answer": result,
            "sources": context_chunks,
            "is_fallback": False
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500