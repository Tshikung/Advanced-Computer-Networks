from itertools import cycle
import requests
from flask import Flask
app = Flask(__name__)
servers = [f"http://127.0.0.1:{p}" for p in (5001, 5002, 5003)]
turn = cycle(servers)

@app.route("/")
def forward():
    for _ in servers:
        url = next(turn)
        try:
            return requests.get(url, timeout=1).text
        except requests.RequestException:
            print("Skipping", url)
    return "No server available", 503

app.run(port=8000)