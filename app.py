from flask import Flask, render_template, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Sample candidates
candidates = {
    "Alice": 0,
    "Bob": 0,
    "Charlie": 0
}

@app.route("/")
def home():
    return render_template("index.html", candidates=candidates)

@app.route("/api/results", methods=["GET"])
def get_results():
    return jsonify(candidates)

@app.route("/api/vote", methods=["POST"])
def vote():
    data = request.get_json()
    name = data.get("candidate")
    if name in candidates:
        candidates[name] += 1
        return jsonify({"success": True, "votes": candidates[name]})
    return jsonify({"success": False, "message": "Invalid candidate"}), 400

if __name__ == "__main__":
    app.run(debug=True)
