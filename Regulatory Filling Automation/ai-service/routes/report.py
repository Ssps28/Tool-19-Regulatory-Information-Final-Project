from flask import Blueprint, request, jsonify, Response
from services.groq_client import call_groq
import json

report_bp = Blueprint('report', __name__)

@report_bp.route('/generate-report', methods=['POST'])
def generate_report():
    try:
        data = request.get_json()
        filing = data.get('filing', '')
        if not filing:
            return jsonify({"error": "No filing provided"}), 400

        prompt = f"""You are a regulatory compliance expert.
Generate a full compliance report for this filing:

{filing}

Respond ONLY with a JSON object, no markdown, no explanation:
{{
  "title": "Report title here",
  "executive_summary": "2-3 sentence summary here",
  "overview": "Detailed overview paragraph here",
  "top_items": ["item 1", "item 2", "item 3"],
  "recommendations": ["recommendation 1", "recommendation 2", "recommendation 3"]
}}"""

        result = call_groq(prompt, temperature=0.5)
        if not result:
            return jsonify({
                "title": "Report Unavailable",
                "executive_summary": "Could not generate report.",
                "overview": "",
                "top_items": [],
                "recommendations": [],
                "is_fallback": True
            })

        result = result.strip()
        if result.startswith("```"):
            result = result.split("```")[1]
            if result.startswith("json"):
                result = result[4:]

        report = json.loads(result)
        report["is_fallback"] = False
        return jsonify(report)

    except Exception as e:
        return jsonify({"error": str(e)}), 500