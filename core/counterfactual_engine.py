class CounterfactualEngine:
    def analyze(self, ranked_df, risk_weight):
        if risk_weight < 0.3:
            return "If the organization is less risk-averse, higher-profit but riskier options may become preferable."
        elif risk_weight > 0.7:
            return "If the organization becomes more risk-averse, safer but lower-profit options may be favored."
        else:
            return "Moderate changes in assumptions are unlikely to change the current decision."
