from flask import Flask, render_template
import socket
from datetime import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "home.html",
        hostname=socket.gethostname(),
        time=datetime.now(),
        environment=os.getenv("ENVIRONMENT", "Development")
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
