from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask is running!"

@app.route("/api/data", methods=["POST"])
def receive_data():
    data = request.get_json()  
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    name = data.get("name", "Guest")
    return jsonify({
        "status": "success",
        "message": f"Data received successfully for {name}!",
        "your_data": data
    })

if __name__ == "__main__":
    app.run(port=5000)