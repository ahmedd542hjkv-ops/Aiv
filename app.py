from flask import Flask, request, jsonify
import google.generativeai as genai
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-pro")

@app.route("/", methods=["POST"])
def chat():
    data = request.get_json()
    text = data.get("text","")
    res = model.generate_content(text)
    return jsonify({"reply": res.text})

if __name__ == "__main__":
    app.run()