## NLP — Emotion Detection (Final Project)

An AI-based web application that detects emotions in English text using the Watson NLP EmotionPredict endpoint. It exposes a simple Flask web UI, a Python package interface, and includes unit tests and static code analysis with Pylint.

### Features
- Emotion detection for anger, disgust, fear, joy, and sadness
- Dominant emotion identification
- Flask web deployment at `http://127.0.0.1:5000`
- Python package `EmotionDetection` for programmatic use
- Unit tests (offline-capable via a lightweight mock)
- Error handling for blank inputs
- Pylint-compliant server with a 10/10 score

### Project Structure
- `EmotionDetection/` — Python package
  - `EmotionDetection/__init__.py` — exports `emotion_detector`
  - `EmotionDetection/emotion_detection.py` — calls Watson API and formats output
- `server.py` — Flask app exposing `/` and `/emotionDetector`
- `templates/index.html` — provided UI
- `static/mywebscript.js` — provided frontend script (calls `/emotionDetector`)
- `test_emotion_detection.py` — unit tests with offline stub
- `screen/` — place all required screenshots here (see list below)

### Setup
Requirements: Python 3.8+, internet for live API calls.

1) Optional: create a virtual environment
   - `python3 -m venv .venv && source .venv/bin/activate`
2) Install dependencies
   - `python3 -m pip install Flask requests pylint`

### Usage
Run the web app:
- `python3 server.py`
- Open `http://127.0.0.1:5000` and enter a sentence, then click “Run Sentiment Analysis”.

Use as a package in Python shell:
- `from EmotionDetection import emotion_detector`
- `emotion_detector("I love this new technology.")`

### Unit Tests
- Run: `python3 test_emotion_detection.py`
- All 5 tests should pass with “OK”.

### Static Code Analysis
- Run: `python3 -m pylint server.py --persistent=n --score=y -r n`
- Expect: “Your code has been rated at 10.00/10”.

### Screenshot Checklist (save to `screen/`)
- `2a_emotion_detection.png` — function code
- `2b_application_creation.png` — Python shell import + test
- `3a_output_formatting.png` — formatted dict function code
- `3b_formatted_output_test.png` — formatted output with ‘joy’
- `4a_packaging.png` — `__init__.py` + folder tree
- `4b_packaging_test.png` — import from package + test
- `5a_unit_testing.png` — unit test code
- `5b_unit_testing_result.png` — unit test run output
- `6a_server.png` — server.py contents
- `6b_deployment_test.png` — deployed web UI test
- `7a_error_handling_function.png` — updated function w/ error handling
- `7b_error_handling_server.png` — server error handling
- `7c_error_handling_interface.png` — blank input UI error
- `8a_server_modified.png` — Pylint-ready server.py
- `8b_static_code_analysis.png` — 10/10 Pylint output

### GitHub
Initialize/add remote (if needed):
- `git remote set-url origin https://github.com/ahmadzainuddin/NLP---Emotion-Detection.git`
- Or: `git remote add origin https://github.com/ahmadzainuddin/NLP---Emotion-Detection.git`

Commit and push:
- `git add .`
- `git commit -m "Finalize Emotion Detection app: package, tests, server, docs"`
- `git push -u origin main` (or your active branch)

If `pylint` or `flask` not found, install with:
- `python3 -m pip install pylint Flask requests`
