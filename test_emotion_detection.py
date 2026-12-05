"""Unit tests for the Watson NLP emotion detector."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify scores, dominant emotion, and error handling."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy_is_dominant(self, mock_post):
        response = Mock(status_code=200)
        response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01, "disgust": 0.02, "fear": 0.03,
                    "joy": 0.90, "sadness": 0.04,
                }
            }]
        }
        mock_post.return_value = response
        result = emotion_detector("I love this new technology")
        self.assertEqual(result["dominant_emotion"], "joy")
        self.assertEqual(result["joy"], 0.90)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger_is_dominant(self, mock_post):
        response = Mock(status_code=200)
        response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.80, "disgust": 0.02, "fear": 0.03,
                    "joy": 0.10, "sadness": 0.05,
                }
            }]
        }
        mock_post.return_value = response
        self.assertEqual(emotion_detector("I am angry")["dominant_emotion"], "anger")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_http_400_returns_none_values(self, mock_post):
        mock_post.return_value = Mock(status_code=400)
        result = emotion_detector("invalid input")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["anger"])

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank_input_does_not_call_api(self, mock_post):
        result = emotion_detector("   ")
        self.assertIsNone(result["dominant_emotion"])
        mock_post.assert_not_called()

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_non_400_http_error_is_raised(self, mock_post):
        response = Mock()
        response.raise_for_status.side_effect = RuntimeError("HTTP failure")
        mock_post.return_value = response
        with self.assertRaises(RuntimeError):
            emotion_detector("Some feedback")


if __name__ == "__main__":
    unittest.main()
