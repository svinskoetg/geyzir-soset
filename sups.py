from flask import Flask, request, jsonify

app = Flask(__name__)

VALID_KEYS = {
    "twizzmodsgod": {
        "success": True,
        "premium": True,
        "features": ["all_access", "premium_mode"],
        "expiresat": "2030-12-31T23:59:59Z"
    }
}

@app.route('/api/v1/check', methods=['POST'])
def check_license():
    data = request.get_json()
    if not data:
        return jsonify({"success": False, "error": "Bad Request"}), 400
        
    user_key = data.get("key")
    if user_key in VALID_KEYS:
        return jsonify(VALID_KEYS[user_key]), 200
    else:
        return jsonify({"success": False, "premium": False, "error": "Invalid Key"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)