import requests
import json


def emotion_detector(text_to_analyze: str):
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, headers=headers, json=payload)

    # If the service returns a bad request (e.g., blank input),
    # return a dict with None values as specified.
    if getattr(response, "status_code", None) == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    # Convert response text to dictionary
    data = json.loads(response.text)

    # Extract emotion scores from known response structure
    # Expected: data["emotionPredictions"][0]["emotion"] contains the scores
    emotions_obj = {}
    try:
        predictions = data.get("emotionPredictions", [])
        if predictions and isinstance(predictions[0], dict):
            emotions_obj = predictions[0].get("emotion", {})
    except AttributeError:
        emotions_obj = {}

    # Fallback: if not found in expected path, try top-level "emotion"
    if not emotions_obj and isinstance(data, dict):
        emotions_obj = data.get("emotion", {})

    # Collect required emotions with defaults
    required = ["anger", "disgust", "fear", "joy", "sadness"]
    scores = {k: float(emotions_obj.get(k, 0.0) or 0.0) for k in required}

    # Determine dominant emotion
    dominant = max(scores, key=scores.get) if scores else None

    # Return formatted output
    result = {
        "anger": scores["anger"],
        "disgust": scores["disgust"],
        "fear": scores["fear"],
        "joy": scores["joy"],
        "sadness": scores["sadness"],
        "dominant_emotion": dominant,
    }
    return result
