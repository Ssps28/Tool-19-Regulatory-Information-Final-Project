from flask import Blueprint, request, jsonify
from services.groq_client import call_groq
from datetime import datetime

describe_bp = Blueprint('describe', __name__)

@describe_bp.route('/describe', methods=['POST'])
def describe():
    try:
        data = request.get_json()
        filing = data.get('filing', '')
        if not filing:
            return jsonify({"error": "No filing provided"}), 400

        prompt = f"""You are a regulatory compliance expert. 
Write a professional description for this regulatory filing:

{filing}

Return a clear, formal 2-3 sentence description."""

        result = call_groq(prompt, temperature=0.3)
        if not result:
            return jsonify({"description": "Description unavailable.", "is_fallback": True, "generated_at": datetime.utcnow().isoformat()})

        return jsonify({
            "description": result,
            "is_fallback": False,
            "generated_at": datetime.utcnow().isoformat()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500