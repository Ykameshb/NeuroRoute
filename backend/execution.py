import time


class ExecutionEngine:

    def __init__(self, model_manager):
        self.model_manager = model_manager

    def execute(self, query, complexity_score=3):

        start_time = time.perf_counter()

        try:
            result = self.model_manager.generate(
                query,
                complexity_score
            )

            execution_time = round(
                time.perf_counter() - start_time, 3
            )

            provider = result.get("provider", "Unknown")

            performance = {
                "provider": provider,
                "response_time": execution_time,
                "success": True,
                "complexity_score": complexity_score
            }

            return {
                "success": True,
                "query": query,
                "result": result,
                "execution_time": execution_time,
                "performance": performance,
                "error": None
            }

        except Exception as e:

            execution_time = round(
                time.perf_counter() - start_time, 3
            )

            performance = {
                "provider": None,
                "response_time": execution_time,
                "success": False,
                "complexity_score": complexity_score
            }

            return {
                "success": False,
                "query": query,
                "result": None,
                "execution_time": execution_time,
                "performance": performance,
                "error": str(e)
            }