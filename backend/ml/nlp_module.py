"""
NLP Sentiment Analysis Module
===============================
Analyzes student text input (journal entries, mood descriptions)
to classify emotional state and supplement burnout prediction.
"""

from textblob import TextBlob


def analyze_sentiment(text: str) -> dict:
    """
    Perform sentiment analysis on student text input.

    Args:
        text: Free-text input from the student (e.g., "I feel exhausted").

    Returns:
        Dictionary with polarity, subjectivity, mood classification, and summary.
    """
    if not text or not text.strip():
        return {
            "polarity": 0.0,
            "subjectivity": 0.0,
            "mood": "neutral",
            "mood_emoji": "😐",
            "summary": "No text provided for analysis.",
        }

    blob = TextBlob(text.strip())
    polarity = round(blob.sentiment.polarity, 3)      # -1 to +1
    subjectivity = round(blob.sentiment.subjectivity, 3)  # 0 to 1

    # ── Classify mood ────────────────────────────────────────────
    if polarity > 0.1:
        mood = "positive"
        mood_emoji = "😊"
    elif polarity < -0.1:
        mood = "negative"
        mood_emoji = "😟"
    else:
        mood = "neutral"
        mood_emoji = "😐"

    # ── Generate summary ─────────────────────────────────────────
    intensity = abs(polarity)
    if intensity > 0.6:
        strength = "strongly"
    elif intensity > 0.3:
        strength = "moderately"
    else:
        strength = "slightly"

    summary = f"Student is feeling {strength} {mood} (polarity: {polarity})."

    return {
        "polarity": polarity,
        "subjectivity": subjectivity,
        "mood": mood,
        "mood_emoji": mood_emoji,
        "summary": summary,
    }


def get_burnout_adjustment(sentiment_result: dict) -> float:
    """
    Calculate a burnout score adjustment based on sentiment.

    Negative mood increases burnout risk; positive decreases it.

    Args:
        sentiment_result: Output from analyze_sentiment().

    Returns:
        Adjustment value (-10 to +10) to add to the burnout score.
    """
    polarity = sentiment_result["polarity"]

    # Negative polarity → increase burnout score (positive adjustment)
    # Positive polarity → decrease burnout score (negative adjustment)
    adjustment = -polarity * 10  # Scale: -10 to +10

    return round(adjustment, 1)
