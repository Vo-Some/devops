"""Python-застосунок для Практичних №13 (CD): проста веб-сторінка з версією."""
import os
import socket

from flask import Flask, jsonify

VERSION = "1.0"
COLOR = "#2b6cb0"

app = Flask(__name__)


@app.get("/")
def index():
    return (
        f"<html><body style='font-family:sans-serif;background:{COLOR};color:white;padding:40px'>"
        f"<h1>Привіт від Python-застосунку!</h1>"
        f"<h2>Версія: {VERSION}</h2>"
        f"<p>Контейнер: {socket.gethostname()} &middot; образ: {os.getenv('IMAGE_TAG', 'local')}</p>"
        f"</body></html>"
    )


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
