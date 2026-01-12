import numpy as np

class UncertaintyModel:
    def apply_noise(self, base_value, noise_level=0.1):
        """
        Adds random variation to a value.
        noise_level = 0.1 means ±10%
        """
        noise = np.random.normal(0, noise_level)
        return base_value * (1 + noise)
