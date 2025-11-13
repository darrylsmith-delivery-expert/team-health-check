from flask import Flask, jsonify, request

app = Flask(__name__)

data = {
    "clarity": 8,
    "collaboration": 7,
    "delivery_flow": 9,
    "technical_confidence": 8,
    "morale": 9
}

@app.route('/health', methods=['GET'])
def get_health():
    avg = sum(data.values()) / len(data)
    return jsonify({"team_health_score": round(avg, 1), "details": data})

if __name__ == "__main__":
    app.run(debug=True)
