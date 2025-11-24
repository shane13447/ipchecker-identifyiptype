from flask import Flask, request, jsonify
from flask_cors import CORS
from functions import identifyIPType

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def identify_ip_type():

    items = request.args.get('items', '')
    
    output = {
        "error": False,
        "items": items,
        "ip_types": {}
    }
    
    if items:
        ip_types = identifyIPType(items)
        output["ip_types"] = ip_types
    else:
        output["ip_types"] = {}

    return jsonify(output), 200, {
        'Access-Control-Allow-Origin': '*',
        'Content-Type': 'application/json'
    }

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=2000, debug=True)

