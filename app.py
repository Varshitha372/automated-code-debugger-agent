from flask import Flask, request, jsonify, render_template
from agent import debug_code

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/debug", methods=["POST"])
def debug():
    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({
            "error": "Please provide code."
        }), 400

    if "language" not in data:
        return jsonify({
            "error": "Please select a programming language."
        }), 400

    code = data["code"]
    language = data["language"]

    try:
        result = debug_code(code, language)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)