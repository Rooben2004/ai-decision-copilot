import numpy as np

class ScenarioAnalyzer:
    def analyze(self, results):
        return {
            "expected_value": float(np.mean(results)),
            "risk": float(np.std(results)),
            "worst_case": float(np.min(results))
        }
