class DecisionSchema:
    def __init__(self):
        self.options = []          # Possible actions
        self.factors = []          # Cost, revenue, time, etc.
        self.constraints = {}      # Budget, limits
        self.uncertainties = []    # Demand fluctuation, delays
        self.objective = None      # Max profit, min risk, balance

    def summary(self):
        return {
            "options": self.options,
            "factors": self.factors,
            "constraints": self.constraints,
            "uncertainties": self.uncertainties,
            "objective": self.objective
        }
