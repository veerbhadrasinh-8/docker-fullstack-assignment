from flask import Flask, request, jsonify
app = Flask(__name__)
@app.get('/health')
def health():
    return jsonify(status='ok')
@app.post('/process')
def process():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error='A JSON object is required'), 400
    name = data.get('name')
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80:
        return jsonify(error='Name must contain 1 to 80 characters'), 400
    return jsonify(message=f'Hello {name.strip()}! Data received successfully.')
