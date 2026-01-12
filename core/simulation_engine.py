import numpy as np
from core.uncertainty_model import UncertaintyModel

class SimulationEngine:
    def __init__(self, iterations=1000):
        self.iterations = iterations
        self.uncertainty = UncertaintyModel()

    def simulate(self, option, base_profit):
        results = []

        for _ in range(self.iterations):
            simulated_profit = self.uncertainty.apply_noise(base_profit)
            results.append(simulated_profit)

        return np.array(results)
