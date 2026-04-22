from pathlib import Path
from flask import Flask, jsonify
from mock_data import get_mock_status
from constants import DEFAULT_PORT

app = Flask(__name__)

@app.route("/")
def index():
    template_path = Path(__file__).parent / "viewer.html"
    with open(template_path, "r", encoding="utf-8") as f:
        return f.read()

@app.route("/api/status")
def api_status():
    return jsonify(get_mock_status())

@app.route("/health")
def health():
    return "OK\n", 200

def main():
    app.run(host="0.0.0.0", port=DEFAULT_PORT, debug=True)

if __name__ == "__main__":
    main()