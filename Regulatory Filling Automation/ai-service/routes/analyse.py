from flask import Blueprint, request, jsonify
from services.groq_client import call_groq
import json

analyse_bp = Blueprint('analyse', __name__)

@analyse_bp.route('/analyse-document', methods=['POST'])
def analyse_document():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({"error": "No text provided"}), 400

        prompt = f"""You are a regulatory compliance expert.
Analyse this document and identify key insights and risks.

Document:
{text}

Respond ONLY with a JSON object, no markdown, no explanation:
{{
  "findings": [
    {{"type": "INSIGHT", "description": "insight here", "severity": "LOW"}},
    {{"type": "RISK", "description": "risk here", "severity": "HIGH"}}
  ]
}}"""

        result = call_groq(prompt, temperature=0.3)
        if not result:
            return jsonify({"findings": [], "is_fallback": True})

        result = result.strip()
        if result.startswith("```"):
            result = result.split("```")[1]
            if result.startswith("json"):
                result = result[4:]

        parsed = json.loads(result)
        parsed["is_fallback"] = False
        return jsonify(parsed)

    except Exception as e:
        return jsonify({"error": str(e)}), 500