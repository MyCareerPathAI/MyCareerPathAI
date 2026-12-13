import os
from flask import Flask, jsonify, render_template, request
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "CareerPath AI backend is connected!"
    })
@app.route("/api/assessment", methods=["POST"])
def assessment():
    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "No assessment data received."
        }), 400

    return jsonify({
        "status": "success",
        "message": "Student assessment received successfully!",
        "student": data
    })
if __name__ == "__main__":
   app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
