from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Flask Backend!"

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    return jsonify({"message": f"Received data for {name} with email {email}"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

