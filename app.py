from flask import Flask, jsonify
from calculator import add, subtract, multiply

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Calculator API is running!",
        "available_routes": {
            "health": "/health",
            "add": "/add/10/20",
            "subtract": "/subtract/20/10",
            "multiply": "/multiply/10/5"
        }
    })
# trigger github actions
@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'service': 'calculator-api'})

@app.route('/add/<int:a>/<int:b>')
def add_route(a, b):
    return jsonify({'result': add(a, b)})

@app.route('/subtract/<int:a>/<int:b>')
def subtract_route(a, b):
    return jsonify({'result': subtract(a, b)})

@app.route('/multiply/<int:a>/<int:b>')
def multiply_route(a, b):
    return jsonify({'result': multiply(a, b)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
