class AmbiguityDetector:
    def __init__(self, data_profile):
        self.data_profile = data_profile

    def detect(self):
        ambiguities = []

        for col, info in self.data_profile.items():
            # Missing values → uncertainty
            if info["missing_values"] > 0:
                ambiguities.append({
                    "column": col,
                    "reason": "Missing values present"
                })

            # Numeric but unclear meaning
            if info["dtype"] in ["int64", "float64"] and info["unique_values"] > 50:
                ambiguities.append({
                    "column": col,
                    "reason": "High variability numeric column"
                })

            # Categorical with many unique values
            if info["dtype"] == "object" and info["unique_values"] > 20:
                ambiguities.append({
                    "column": col,
                    "reason": "High-cardinality categorical column"
                })

        return ambiguities
