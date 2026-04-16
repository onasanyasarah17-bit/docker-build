from flask import Flask

app = Flask(__name__)

# Endpoint 1
@app.route("/")
def home():
    return "Hello, welcome to my first Docker app!"

# Endpoint 2
@app.route("/status")
def status():
    return "Docker App is running successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
