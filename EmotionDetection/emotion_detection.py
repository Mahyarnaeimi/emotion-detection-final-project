"""Emotion detection helper using Watson NLP EmotionPredict endpoint."""

import json
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

EMOTION_ENDPOINT = (
    "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}


def _normalize_scores(scores: Dict[str, Optional[float]]) -> Dict[str, Optional[float]]:
    """Ensure the returned dictionary contains all expected emotion keys."""
    normalized = {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }
    normalized.update(scores)
    return normalized


def _extract_emotion_scores(parsed: Any) -> Dict[str, Optional[float]]:
    """Recursively extract emotion scores from the parsed API response."""
    if not isinstance(parsed, dict):
        return {}

    emotion_keys = {"anger", "disgust", "fear", "joy", "sadness"}
    if emotion_keys.issubset(parsed.keys()):
        return {key: parsed.get(key) for key in sorted(emotion_keys)}

    for value in parsed.values():
        if isinstance(value, dict):
            found = _extract_emotion_scores(value)
            if found:
                return found
        if isinstance(value, list):
            for element in value:
                if isinstance(element, dict):
                    found = _extract_emotion_scores(element)
                    if found:
                        return found

    return {}


def emotion_detector(text_to_analyze: str) -> Dict[str, Optional[float]]:
    """Predict emotion scores for provided text using the Watson EmotionPredict API.

    Args:
        text_to_analyze: The text to analyze for emotional content.

    Returns:
        A dictionary with emotion scores and the dominant emotion key.
    """
    if text_to_analyze is None or not str(text_to_analyze).strip():
        return _normalize_scores({})

    payload = {"raw_document": {"text": text_to_analyze}}
    encoded_payload = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        EMOTION_ENDPOINT,
        data=encoded_payload,
        headers={"Content-Type": "application/json", **HEADERS},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            response_data = response.read().decode("utf-8")
            parsed = json.loads(response_data)
    except urllib.error.HTTPError as error:
        if error.code == 400:
            return _normalize_scores({})
        raise
    except urllib.error.URLError:
        return _normalize_scores({})
    except Exception:
        return _normalize_scores({})

    emotions = _extract_emotion_scores(parsed)

    emotions = _normalize_scores(emotions)
    scores = {
        key: value for key, value in emotions.items() if key != "dominant_emotion"
    }
    max_score = None
    dominant_emotion = None
    for emotion, score in scores.items():
        if score is None:
            continue
        if max_score is None or score > max_score:
            max_score = score
            dominant_emotion = emotion

    emotions["dominant_emotion"] = dominant_emotion
    return emotions
