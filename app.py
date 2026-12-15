from flask import Flask, request, jsonify, render_template
from chatbot import get_chatbot_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({"status": "success", "message": "Backend is working!"})


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "")

        if not isinstance(user_message, str):
            return jsonify({"answer": "Please enter a valid text question."}), 400

        if not user_message.strip():
            return jsonify({"answer": "Please enter a question."}), 400

        response = get_chatbot_response(user_message)

        return jsonify({"answer": response})

    except Exception:
        app.logger.exception("Error while processing chatbot question")
        return jsonify({
            "answer": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)