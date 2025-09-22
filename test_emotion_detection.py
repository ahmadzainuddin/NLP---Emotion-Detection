import json
import sys
import types
import unittest


def _mock_response_json_for_text(text: str) -> str:
    base = {
        "anger": 0.1,
        "disgust": 0.1,
        "fear": 0.1,
        "joy": 0.1,
        "sadness": 0.1,
    }
    t = text.lower()
    if "glad" in t:
        base["joy"] = 0.9
    elif "mad" in t:
        base["anger"] = 0.9
    elif "disgust" in t or "disgusted" in t:
        base["disgust"] = 0.9
    elif "sad" in t:
        base["sadness"] = 0.9
    elif "afraid" in t:
        base["fear"] = 0.9

    payload = {"emotionPredictions": [{"emotion": base}]}
    return json.dumps(payload)


class _FakeResponse:
    def __init__(self, text: str, status_code: int = 200):
        self.text = text
        self.status_code = status_code

def _mock_post(url, headers=None, json=None):  # noqa: A002
    # Extract the text sent to the API
    text = ""
    try:
        text = (json or {}).get("raw_document", {}).get("text", "")
    except Exception:
        text = ""
    status = 400 if text.strip() == "" else 200
    return _FakeResponse(_mock_response_json_for_text(text), status_code=status)


# Provide a lightweight fallback for the `requests` module if unavailable
try:
    import requests  # type: ignore
except Exception:  # pragma: no cover
    requests = types.ModuleType("requests")
    requests.post = _mock_post  # type: ignore[attr-defined]
    sys.modules["requests"] = requests


from EmotionDetection import emotion_detector


class EmotionDetectionTests(unittest.TestCase):
    def test_joy(self):
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger(self):
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_disgust(self):
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result["dominant_emotion"], "disgust")

    def test_sadness(self):
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_fear(self):
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result["dominant_emotion"], "fear")


if __name__ == "__main__":
    unittest.main(verbosity=2)
