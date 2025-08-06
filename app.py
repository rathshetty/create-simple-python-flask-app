from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return jsonify({'message': 'Welcome to the Flask app!'}), 200

@app.route('/api/data', methods=['POST'])
def get_data():
    try:
        data = request.json
        return jsonify({'received_data': data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)