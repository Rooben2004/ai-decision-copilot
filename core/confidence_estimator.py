class ConfidenceEstimator:
    def estimate(self, expected_profit, risk):
        if expected_profit <= 0:
            return 0

        confidence = 100 - (risk / expected_profit) * 100
        return round(max(0, min(confidence, 100)), 2)
