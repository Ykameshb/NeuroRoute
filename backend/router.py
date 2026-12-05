from backend.complexity import ComplexityEstimator
from backend.model_manager import ModelManager
from backend.execution import ExecutionEngine
from backend.confidence import ConfidenceScorer
from backend.escalation import EscalationEngine
from backend.history import HistoryManager


class AdaptiveRouter:

    def __init__(self):

        self.estimator = ComplexityEstimator()
        self.model_manager = ModelManager()
        self.execution_engine = ExecutionEngine(self.model_manager)
        self.confidence_scorer = ConfidenceScorer()
        self.escalation_engine = EscalationEngine()
        self.history_manager = HistoryManager()

    def route(self, query):

        # STEP 1: Estimate query complexity
        analysis = self.estimator.estimate(query)
        complexity_score = analysis["complexity_score"]

        # STEP 2: Recommend model category
        if complexity_score <= 2:
            selected_model = "Small Model"
        elif complexity_score <= 3:
            selected_model = "Medium Model"
        else:
            selected_model = "Large Model"

        # STEP 3: Generate initial response
        execution = self.execution_engine.execute(
            query,
            complexity_score
        )

        if not execution["success"]:
            return {
                "query": query,
                "status": "failed",
                "error": execution["error"]
            }

        model_result = execution["result"]
        answer = model_result["answer"]

        # STEP 4: Calculate initial confidence
        confidence = self.confidence_scorer.calculate_confidence(
            query,
            answer
        )

        # STEP 5: Check escalation requirement
        escalation = self.escalation_engine.should_escalate(
            confidence,
            complexity_score
        )

        # STEP 6: Get available providers
        available_providers = self.model_manager.available_providers()

        escalation_performed = False
        escalation_attempts = []

        # STEP 7: Try alternative providers when escalation is required
        if escalation["escalate"]:

            for provider in available_providers:

                if provider == model_result["provider"]:
                    continue

                try:
                    alternative_result = (
                        self.model_manager.generate_with_provider(
                            query,
                            provider
                        )
                    )

                    alternative_confidence = (
                        self.confidence_scorer.calculate_confidence(
                            query,
                            alternative_result["answer"]
                        )
                    )

                    escalation_attempts.append({
                        "provider": provider,
                        "confidence": alternative_confidence["confidence_score"],
                        "status": "success"
                    })

                    if (
                        alternative_confidence["confidence_score"]
                        > confidence["confidence_score"]
                    ):

                        answer = alternative_result["answer"]
                        model_result = alternative_result
                        confidence = alternative_confidence
                        escalation_performed = True
                        break

                except Exception as error:

                    escalation_attempts.append({
                        "provider": provider,
                        "status": "failed",
                        "error": str(error)
                    })

        # STEP 8: Prepare final results
        final_result = {
            "query": query,
            "complexity_score": complexity_score,
            "recommended_model": selected_model,
            "answer": answer,
            "provider": model_result["provider"],
            "confidence": confidence,
            "escalation": escalation,
            "escalation_performed": escalation_performed,
            "escalation_attempts": escalation_attempts,
            "available_providers": available_providers,
            "reasons": analysis["reasons"],
            "execution_time": execution["execution_time"],
            "status": model_result["status"]
        }

        # STEP 9: Save execution history
        self.history_manager.save_execution(final_result)

        return final_result