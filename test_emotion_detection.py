"""Unit tests for the Emotion Detection package."""

import json
import unittest
from unittest.mock import MagicMock, patch

from EmotionDetection.emotion_detection import emotion_detector


def _mock_response_for_text(text):
    mapping = {
        "I am so happy and excited.": {
            "document": {"anger": 0.0, "disgust": 0.0, "fear": 0.0, "joy": 0.95, "sadness": 0.05}
        },
        "I am furious and enraged.": {
            "document": {"anger": 0.92, "disgust": 0.03, "fear": 0.02, "joy": 0.0, "sadness": 0.03}
        },
        "This makes me feel disgusted and grossed out.": {
            "document": {"anger": 0.05, "disgust": 0.9, "fear": 0.03, "joy": 0.0, "sadness": 0.02}
        },
        "I am very sad and depressed.": {
            "document": {"anger": 0.02, "disgust": 0.0, "fear": 0.01, "joy": 0.0, "sadness": 0.97}
        },
        "I am terrified and afraid.": {
            "document": {"anger": 0.0, "disgust": 0.0, "fear": 0.93, "joy": 0.0, "sadness": 0.07}
        },
    }
    response = MagicMock()
    response.read.return_value = json.dumps(mapping[text]).encode("utf-8")
    response.__enter__.return_value = response
    response.__exit__.return_value = None
    return response


class EmotionDetectionTest(unittest.TestCase):
    """Test emotion detector returns the correct dominant emotion."""

    @patch("EmotionDetection.emotion_detection.urllib.request.urlopen")
    def test_dominant_emotion_joy(self, mock_urlopen):
        mock_urlopen.return_value = _mock_response_for_text("I am so happy and excited.")
        result = emotion_detector("I am so happy and excited.")
        self.assertEqual(result.get("dominant_emotion"), "joy")

    @patch("EmotionDetection.emotion_detection.urllib.request.urlopen")
    def test_dominant_emotion_anger(self, mock_urlopen):
        mock_urlopen.return_value = _mock_response_for_text("I am furious and enraged.")
        result = emotion_detector("I am furious and enraged.")
        self.assertEqual(result.get("dominant_emotion"), "anger")

    @patch("EmotionDetection.emotion_detection.urllib.request.urlopen")
    def test_dominant_emotion_disgust(self, mock_urlopen):
        mock_urlopen.return_value = _mock_response_for_text("This makes me feel disgusted and grossed out.")
        result = emotion_detector("This makes me feel disgusted and grossed out.")
        self.assertEqual(result.get("dominant_emotion"), "disgust")

    @patch("EmotionDetection.emotion_detection.urllib.request.urlopen")
    def test_dominant_emotion_sadness(self, mock_urlopen):
        mock_urlopen.return_value = _mock_response_for_text("I am very sad and depressed.")
        result = emotion_detector("I am very sad and depressed.")
        self.assertEqual(result.get("dominant_emotion"), "sadness")

    @patch("EmotionDetection.emotion_detection.urllib.request.urlopen")
    def test_dominant_emotion_fear(self, mock_urlopen):
        mock_urlopen.return_value = _mock_response_for_text("I am terrified and afraid.")
        result = emotion_detector("I am terrified and afraid.")
        self.assertEqual(result.get("dominant_emotion"), "fear")


if __name__ == "__main__":
    unittest.main()
