"""Тонкий веб-слой на Flask поверх бизнес-логики.

Это то, что мы в итоге соберём в Docker-образ и задеплоим.
"""

from flask import Flask, jsonify, request

from app.logic import slugify, word_count

app = Flask(__name__)


@app.get("/health")
def health():
    """Healthcheck — CI/CD и оркестраторы дёргают такие эндпоинты."""
    return jsonify(status="ok"), 200


@app.get("/api/slugify")
def api_slugify():
    text = request.args.get("text", "")
    return jsonify(input=text, slug=slugify(text), words=word_count(text))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
