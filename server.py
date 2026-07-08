"""Flask server for the Emotion Detection final project."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/")
def index():
    """Render the home page for the emotion detector."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analyze a text query parameter and return emotion scores."""
    text_to_analyze = request.args.get("textToAnalyze")
    if text_to_analyze is None or not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    scores = emotion_detector(text_to_analyze)
    if scores.get("dominant_emotion") is None:
        return "Invalid text! Please try again!"

    return (
        f"anger={scores['anger']}, disgust={scores['disgust']}, fear={scores['fear']}, "
        f"joy={scores['joy']}, sadness={scores['sadness']}, "
        f"dominant_emotion={scores['dominant_emotion']}"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
