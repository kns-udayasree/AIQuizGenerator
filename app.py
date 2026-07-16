import os, json, traceback
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from pptx import Presentation
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return render_template("index.html")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"))

def parse_pptx(file):
    prs = Presentation(file)
    texts = []
    for slide in prs.slides:
        parts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                parts.append(shape.text_frame.text)
            elif hasattr(shape, "shapes"):
                for sub in shape.shapes:
                    if sub.has_text_frame:
                        parts.append(sub.text_frame.text)
        slide_text = " ".join(parts).strip()
        if slide_text:
            texts.append(slide_text)
    return texts

def generate_mcq(text, count, difficulty):
    prompt = f"""From the following slides content, generate {count} multiple-choice questions at '{difficulty}' difficulty.
Each question must have exactly 4 options (A-D) with one correct answer.

Return ONLY valid JSON array:
[
  {{
    "question": "...",
    "options": {{"A":"...","B":"...","C":"...","D":"..."}},
    "answer": "A",
    "explanation": "Why this is correct"
  }}
]

Slides content:
{text[:8000]}"""
    r = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    content = r.choices[0].message.content.strip()
    if content.startswith("```json"): content = content[7:]
    if content.startswith("```"): content = content[3:]
    if content.endswith("```"): content = content[:-3]
    return json.loads(content.strip())

@app.route("/api/generate", methods=["POST"])
def generate():
    file = request.files.get("file")
    if not file or not file.filename.endswith(".pptx"):
        return jsonify({"error": "Please upload a .pptx file"}), 400
    try:
        count = int(request.form.get("count", 5))
        difficulty = request.form.get("difficulty", "Simple")
        if count < 5 or count > 30: count = 5
        slides = parse_pptx(file)
        if not slides:
            return jsonify({"error": "No text found in slides"}), 400
        quiz = generate_mcq("\n\n".join(slides), count, difficulty)
        return jsonify({"slides": len(slides), "quiz": quiz})
    except Exception:
        app.logger.error(traceback.format_exc())
        return jsonify({"error": "Failed to generate quiz. Please try again."}), 500

@app.route("/api/explain", methods=["POST"])
def explain():
    data = request.get_json(silent=True) or {}
    required = ["question", "user_answer", "user_text", "correct_answer", "correct_text"]
    missing = [k for k in required if k not in data]
    if missing:
        return jsonify({"error": f"Missing field(s): {', '.join(missing)}"}), 400
    try:
        prompt = f"""Question: {data['question']}
Your answer: {data['user_answer']} ({data['user_text']})
Correct answer: {data['correct_answer']} ({data['correct_text']})

Explain why the correct answer is right and why the user's answer is wrong in 2-3 sentences."""
        r = client.chat.completions.create(
            model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5
        )
        return jsonify({"explanation": r.choices[0].message.content})
    except Exception:
        app.logger.error(traceback.format_exc())
        return jsonify({"error": "Failed to generate explanation."}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)