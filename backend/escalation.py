class EscalationEngine:

    def __init__(self, confidence_threshold=50):
        self.confidence_threshold = confidence_threshold

    def should_escalate(self, confidence_result, complexity_score):

        confidence = confidence_result.get("confidence_score", 0)

        reasons = []

        # Escalate only when confidence is low
        if confidence < self.confidence_threshold:
            reasons.append("Low confidence detected")

        escalate = len(reasons) > 0

        if escalate:
            action = "Escalate to alternative provider"
        else:
            action = "Current response accepted"

        return {
            "escalate": escalate,
            "action": action,
            "reasons": reasons
        }