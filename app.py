from flask import Flask, jsonify, request, abort

def create_app():
    app = Flask(__name__)

    ITEMS = {
        1: {"id": 1, "name": "Alpha", "value": 100},
        2: {"id": 2, "name": "Beta", "value": 200},
    }

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify(status="ok")

    @app.route("/items", methods=["GET"])
    def list_items():
        return jsonify(list(ITEMS.values()))

    @app.route("/items/<int:item_id>", methods=["GET"])
    def get_item(item_id):
        item = ITEMS.get(item_id)
        if not item:
            abort(404)
        return jsonify(item)

    @app.route("/items", methods=["POST"])
    def create_item():
        data = request.get_json(force=True)
        if not data or "name" not in data or "value" not in data:
            abort(400)
        new_id = max(ITEMS.keys(), default=0) + 1
        item = {"id": new_id, "name": data["name"], "value": data["value"]}
        ITEMS[new_id] = item
        return jsonify(item), 201

    return app


# ✅ This line is what tests & gunicorn import
app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
