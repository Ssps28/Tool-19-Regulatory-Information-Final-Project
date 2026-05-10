from flask import Blueprint, request, jsonify
from services.groq_client import call_groq
import json

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/recommend', methods=['POST'])
def recommend():
    try:
        data = request.get_json()
        filing = data.get('filing', '')
        if not filing:
            return jsonify({"error": "No filing provided"}), 400

        prompt = f"""You are a regulatory compliance expert.
Based on this regulatory filing, provide exactly 3 actionable recommendations.

Filing: {filing}

Respond ONLY with a JSON array, no explanation, no markdown. Example format:
[
  {{"action_type": "REVIEW", "description": "Review the filing for completeness", "priority": "HIGH"}},
  {{"action_type": "UPDATE", "description": "Update the compliance records", "priority": "MEDIUM"}},
  {{"action_type": "NOTIFY", "description": "Notify relevant stakeholders", "priority": "LOW"}}
]"""

        result = call_groq(prompt, temperature=0.3)
        if not result:
            return jsonify({"recommendations": [], "is_fallback": True})

        # Clean and parse JSON
        result = result.strip()
        if result.startswith("```"):
            result = result.split("```")[1]
            if result.startswith("json"):
                result = result[4:]
        recommendations = json.loads(result)

        return jsonify({
            "recommendations": recommendations,
            "is_fallback": False
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500