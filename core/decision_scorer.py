class DecisionScorer:
    def __init__(self, risk_weight=0.5):
        self.risk_weight = risk_weight

    def score(self, expected_profit, risk):
        return expected_profit - (self.risk_weight * risk)
