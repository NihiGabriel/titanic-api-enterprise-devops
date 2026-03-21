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

def wait_for_db():
    retries = 5
    while retries > 0:
        try:
            # Try connecting using your env var
            conn = psycopg2.connect(os.environ.get('DATABASE_URL'))
            conn.close()
            return True
        except:
            print("Waiting for database...")
            time.sleep(5)
            retries -= 1
    return False

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    # In Dev, debug=True is helpful for hot-reload
    debug_mode = os.environ.get("FLASK_ENV") == "development"
    wait_for_db()
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
