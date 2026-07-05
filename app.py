import os
from flask import Flask, jsonify
 
app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "dev")
 
@app.get("/health/ready")
def ready():
    return jsonify(status="ok"), 200
 
@app.get("/health/live")
def live():
    return jsonify(status="ok"), 200
 
@app.get("/")
def index():
    return jsonify(message="hello v2 from the lab", version=VERSION), 200
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

