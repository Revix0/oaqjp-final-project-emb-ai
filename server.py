"""Flask web application for Watson NLP emotion detection."""

import requests
from flask import Flask, render_template, request

from EmotionDetection import emotion_detection

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    """Render the emotion detection interface."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["GET"])
def emotion_detector_route():
    """Analyse text supplied through the textToAnalyze query parameter."""
    text_to_analyze = request.args.get("textToAnalyze", "")

    if not text_to_analyze.strip():
        return "Invalid text! Please try again!", 400

    try:
        result = emotion_detection.emotion_detector(text_to_analyze)
    except (requests.RequestException, ValueError, KeyError, IndexError):
        app.logger.exception("Emotion detection request failed")
        return "Unable to analyse the supplied text. Please try again.", 502

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!", 400

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    # Static analysis command: pylint server.py
    app.run(host="0.0.0.0", port=5000, debug=False)
