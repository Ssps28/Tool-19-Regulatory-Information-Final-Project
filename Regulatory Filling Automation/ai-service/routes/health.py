from flask import Blueprint, jsonify
from datetime import datetime

health_bp = Blueprint('health', __name__)
start_time = datetime.utcnow()

@health_bp.route('/health', methods=['GET'])
def health():
    uptime = (datetime.utcnow() - start_time).seconds
    return jsonify({
        "status": "healthy",
        "model": "llama-3.3-70b-versatile",
        "chromadb": "connected",
        "uptime_seconds": uptime
    })