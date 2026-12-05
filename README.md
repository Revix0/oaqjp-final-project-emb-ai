# Emotion Detection — Watson NLP

An AI-powered web application that analyses customer feedback and identifies anger, disgust, fear, joy, and sadness.

## Run locally

```bash
python3 -m pip install -r requirements.txt
python3 server.py
```

Open http://127.0.0.1:5000.

## Tests and static analysis

```bash
python3 -m unittest -v
pylint server.py
```

The Watson NLP model is hosted by IBM Skills Network, so internet access is required.

## Project structure

```text
EmotionDetection/
    __init__.py
    emotion_detection.py
templates/
    index.html
static/
    mywebscript.js
server.py
test_emotion_detection.py
requirements.txt
```
