import os
import time
from flask import Flask, jsonify, request  # Fixed: added request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Senior Move: Let PrometheusMetrics handle everything. 
# It automatically provides request counts and latency.
metrics = PrometheusMetrics(app, group_by='endpoint')

# Custom static info for your Grafana Dashboard
metrics.info('app_info', 'Titanic API info', version='1.0.0')

@app.route("/health")
def health():
    return jsonify({
        "service": "titanic-api",
        "status": "healthy",
        "version": "1.0.0"
    }), 200

@app.route("/")
def index():
    return "Titanic API is running!"

# Note: You don't need DispatcherMiddleware or manual Counters anymore.
# prometheus_flask_exporter handles 'flask_http_request_total' 
# and 'flask_http_request_duration_seconds' out of the box.

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    # In Dev, debug=True is helpful for hot-reload
    debug_mode = os.environ.get("FLASK_ENV") == "development"
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
