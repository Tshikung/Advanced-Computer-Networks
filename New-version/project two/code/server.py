import sys
from flask import Flask
app = Flask(__name__)
port = int(sys.argv[1])

@app.route("/")
def home():
    return f"Served by server on port {port}"

app.run(port=port)