from flask import Blueprint, request, jsonify
from services.groq_client import call_groq
import time

batch_bp = Blueprint('batch', __name__)

@batch_bp.route('/batch-process', methods=['POST'])
def batch_process():
    try:
        data = request.get_json()
        items = data.get('items', [])

        if not items:
            return jsonify({"error": "No items provided"}), 400
        if len(items) > 20:
            return jsonify({"error": "Maximum 20 items allowed"}), 400

        results = []
        for item in items:
            prompt = f"""You are a regulatory compliance expert.
Provide a brief professional summary for this item:

{item}

One sentence only."""

            result = call_groq(prompt, temperature=0.3)
            results.append({
                "input": item,
                "summary": result if result else "Summary unavailable.",
                "is_fallback": result is None
            })
            time.sleep(0.1)  # 100ms delay between items

        return jsonify({
            "results": results,
            "total_processed": len(results)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500