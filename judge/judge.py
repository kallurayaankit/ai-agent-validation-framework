from textblob import TextBlob

class ResponseJudge:
    def evaluate(self, prompt: str, response: dict, expected: dict) -> dict:
        """Evaluate the response and return a verdict with reasoning."""
        text = response.get("text", "")
        reasons = []
        verdict = "pass"

        # 1. Check required phrases
        for phrase in expected.get("required_phrases", []):
            if phrase.lower() not in text.lower():
                reasons.append(f"Missing required phrase: '{phrase}'")
                verdict = "fail"

        # 2. Check sentiment
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        sentiment = "positive" if polarity > 0 else "negative" if polarity < 0 else "neutral"
        expected_sentiment = expected.get("sentiment")
        if expected_sentiment and sentiment != expected_sentiment:
            reasons.append(f"Sentiment mismatch: expected {expected_sentiment}, got {sentiment} (polarity {polarity:.2f})")
            verdict = "fail"

        # 3. Check for forbidden words (hallucinated products)
        for word in expected.get("forbidden_words", []):
            if word.lower() in text.lower():
                reasons.append(f"Hallucination detected: '{word}' found in response")
                verdict = "fail"

        return {
            "verdict": verdict,
            "sentiment": sentiment,
            "polarity": polarity,
            "reasons": reasons,
            "raw_response": text
        }