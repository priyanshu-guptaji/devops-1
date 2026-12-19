from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from DevOps!"

@app.route("/health")
def health():
    return {"status": "fail"}