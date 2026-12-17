from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/add")
def add():
    data = request.get_json(silent=True) or {}
    a, b = data.get("a"), data.get("b")
    ok = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not ok(a) or not ok(b):
        return jsonify(error="a and b must be numbers"), 400
    return jsonify(result=a + b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
