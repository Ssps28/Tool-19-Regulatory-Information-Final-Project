from flask import Flask
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Register all route blueprints
from routes.describe import describe_bp
from routes.recommend import recommend_bp
from routes.report import report_bp
from routes.query import query_bp
from routes.analyse import analyse_bp
from routes.batch import batch_bp
from routes.health import health_bp

app.register_blueprint(describe_bp)
app.register_blueprint(recommend_bp)
app.register_blueprint(report_bp)
app.register_blueprint(query_bp)
app.register_blueprint(analyse_bp)
app.register_blueprint(batch_bp)
app.register_blueprint(health_bp)

if __name__ == '__main__':
    print("Starting AI Service...")
    app.run(debug=True, port=5000)