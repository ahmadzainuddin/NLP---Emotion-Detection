"""Flask web server for the EmotionDetection package.

Exposes two routes:
- "/": Serves the index page.
- "/emotionDetector": Accepts a query parameter `textToAnalyze` and returns
  a human-readable summary of emotions or an error message for invalid input.
"""

from json import JSONDecodeError
from flask import Flask, request, render_template
import requests

from EmotionDetection import emotion_detector


app = Flask(__name__, static_folder="static", template_folder="templates")


@app.route("/")
def index() -> str:
    """Render the application home page."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["GET"])  # required route name
def detect_emotion() -> str:
    """Analyze text and return formatted emotion summary or an error message."""
    text_to_analyze = request.args.get("textToAnalyze", "")

    try:
        result = emotion_detector(text_to_analyze)
    except (requests.RequestException, JSONDecodeError, KeyError, TypeError, ValueError):
        # For robustness, return the same invalid text message
        return "Invalid text! Please try again!"

    # If dominant_emotion is None, treat it as invalid input
    if not result or result.get("dominant_emotion") is None:
        return "Invalid text! Please try again!"

    anger = result.get("anger", 0.0)
    disgust = result.get("disgust", 0.0)
    fear = result.get("fear", 0.0)
    joy = result.get("joy", 0.0)
    sadness = result.get("sadness", 0.0)
    dominant = result.get("dominant_emotion", "unknown")

    response_text = (
        "For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, 'fear': {fear}, "
        f"'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant}."
    )
    return response_text


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
