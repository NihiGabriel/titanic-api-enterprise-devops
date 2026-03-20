import os
from flask import Flask, jsonify

app = Flask(__name__)

# Add this for Part 1 & Part 2 requirements
@app.route("/health")
def health():
    return {
        "status": "healthy",
        "service": "titanic-api",
        "version": "1.0.0"
    }, 200

@app.route("/")
def index():
    return "Titanic API is running!"

if __name__ == "__main__":
    # Use ENV for port and debug mode
    port = int(os.environ.get("PORT", 8000))
    debug_mode = os.environ.get("FLASK_ENV") == "development"
    app.run(host='0.0.0.0', port=port, debug=True)


# if __name__ == "__main__":
#     # Use ENV for port to be flexible
#     port = int(os.environ.get("PORT", 8000))
#     app.run(host='0.0.0.0', port=port)
