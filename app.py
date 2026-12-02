from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/process", methods=["POST"])
def process_bands():
    data = request.get_json(silent=True) or {}
    return jsonify({"status": "ok", "received": data}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
