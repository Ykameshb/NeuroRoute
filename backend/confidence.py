import re


class ConfidenceScorer:

    def calculate_confidence(self, query, answer):

        score = 100
        reasons = []

        # Check whether the answer is empty
        if not answer or len(answer.strip()) == 0:
            return {
                "confidence_score": 0,
                "confidence_level": "Very Low",
                "reasons": ["Empty response"]
            }

        # Check answer length
        if len(answer.split()) < 10:
            score -= 20
            reasons.append("Very short response")

        # Check for uncertainty indicators
        uncertainty_words = [
            "maybe", "perhaps", "possibly",
            "might", "not sure", "uncertain"
        ]

        for word in uncertainty_words:
            if word in answer.lower():
                score -= 5
                reasons.append("Uncertainty detected")
                break

        # Check whether the answer addresses the query
        query_words = set(re.findall(r'\w+', query.lower()))
        answer_words = set(re.findall(r'\w+', answer.lower()))

        if query_words:
            overlap = len(query_words.intersection(answer_words))
            relevance = overlap / len(query_words)

            if relevance < 0.1:
                score -= 25
                reasons.append("Low query relevance")

        score = max(0, min(score, 100))

        # Determine confidence level
        if score >= 80:
            level = "High"
        elif score >= 50:
            level = "Medium"
        else:
            level = "Low"

        if not reasons:
            reasons.append("No basic confidence warning detected")

        return {
            "confidence_score": score,
            "confidence_level": level,
            "reasons": reasons
        }