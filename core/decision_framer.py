class DecisionFramer:
    def __init__(self, data_profile):
        self.data_profile = data_profile

    def frame(self, schema):
        for col, info in self.data_profile.items():
            # Numeric columns → potential factors
            if "int" in info["dtype"] or "float" in info["dtype"]:
                schema.factors.append(col)

            # Columns with many missing values → uncertainty
            if info["missing_values"] > 0:
                schema.uncertainties.append(col)

        return schema
