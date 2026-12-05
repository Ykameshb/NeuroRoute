import re


class ComplexityEstimator:

    def estimate(self, query):

        query = query.lower().strip()

        words = re.findall(r'\w+', query)
        word_count = len(words)

        score = 1
        reasons = []

        # 1. Conversational query detection
        simple_phrases = [
            "hello",
            "hi",
            "hey",
            "good morning",
            "good evening",
            "thank you",
            "thanks",
            "how are you"
        ]

        if any(
            re.search(rf"\b{re.escape(phrase)}\b", query)
            for phrase in simple_phrases
        ):

            score = 1
            reasons.append("Simple conversational query")

        else:

            # 2. Query length
            if word_count > 15:
                score += 1
                reasons.append("Moderate query length")

            if word_count > 35:
                score += 1
                reasons.append("Long and detailed query")

            # 3. Moderate reasoning
            moderate_keywords = [
                "explain",
                "describe",
                "summarize",
                "what is",
                "how does",
                "how do",
                "list",
                "advantages",
                "disadvantages"
            ]

            detected_moderate = [
                keyword for keyword in moderate_keywords
                if keyword in query
            ]

            if detected_moderate:

                score += 1
                reasons.append("Moderate reasoning detected")

            # 4. Complex reasoning
            complex_keywords = [
                "analyze",
                "compare",
                "evaluate",
                "architecture",
                "optimize",
                "predict",
                "design",
                "research",
                "justify",
                "recommend",
                "calculate",
                "implement",
                "develop",
                "debug",
                "prove",
                "derive"
            ]

            detected_complex = [
                keyword for keyword in complex_keywords
                if keyword in query
            ]

            if detected_complex:

                score += 2

                reasons.append(
                    "Complex reasoning detected: "
                    + ", ".join(detected_complex)
                )

            # 5. Multiple requirements
            conjunction_count = len(
                re.findall(r'\band\b', query)
            )

            if query.count(",") >= 2 or conjunction_count >= 3:

                score += 1

                reasons.append(
                    "Multiple requirements detected"
                )

        # 6. Keep score between 1 and 5
        score = max(1, min(score, 5))

        # 7. Model recommendation
        if score <= 2:

            model = "Small Model"

        elif score == 3:

            model = "Medium Model"

        else:

            model = "Large Model"

        return {
            "query": query,
            "word_count": word_count,
            "complexity_score": score,
            "recommended_model": model,
            "reasons": reasons
        }