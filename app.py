
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 暫存錨點資料；伺服器重啟後會清空
anchors = {}


@app.get("/")
def home():
    return jsonify({
        "service": "MallNav XY Anchor API",
        "status": "online"
    })


@app.get("/health")
def health():
    return jsonify({"ok": True})


@app.get("/api/anchors")
def list_anchors():
    return jsonify(list(anchors.values()))


@app.post("/api/anchors")
def create_anchor():
    data = request.get_json(silent=True) or {}
    anchor_id = str(data.get("id", "")).strip()

    if not anchor_id:
        return jsonify({"error": "id is required"}), 400

    try:
        x = float(data["x"])
        y = float(data["y"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "x and y must be numbers"}), 400

    anchor = {
        "id": anchor_id,
        "x": x,
        "y": y,
        "label": str(data.get("label", "")).strip()
    }

    anchors[anchor_id] = anchor
    return jsonify(anchor), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
