# Emotion Detection Final Project

This project implements an IBM/Coursera Python for AI Application Development final project using the Watson NLP EmotionPredict endpoint.

## Project structure

```
final_project/
    EmotionDetection/
        __init__.py
        emotion_detection.py
    server.py
    test_emotion_detection.py
    templates/
        index.html
    README.md
```

## Files

- `EmotionDetection/__init__.py`: package entry point.
- `EmotionDetection/emotion_detection.py`: contains `emotion_detector(text_to_analyze)`.
- `server.py`: Flask app with `/` and `/emotionDetector` routes.
- `test_emotion_detection.py`: unit tests for dominant emotion detection.
- `templates/index.html`: simple form for text submission.

## Requirements

- Python 3.8+
- Flask

## Installation

```bash
python -m pip install Flask
```

## Running the app

```bash
cd final_project
python server.py
```

Then open `http://0.0.0.0:5000/` in a browser.

## Running tests

```bash
cd final_project
python -m unittest test_emotion_detection.py
```

## Notes

- The server sends a POST request to the Watson EmotionPredict endpoint with header `grpc-metadata-mm-model-id: emotion_aggregated-workflow_lang_en_stock`.
- `emotion_detector` returns `anger`, `disgust`, `fear`, `joy`, `sadness`, and `dominant_emotion`.
- If invalid text or a `400` response occurs, all returned values are `None`.
