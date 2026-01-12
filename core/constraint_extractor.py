class ConstraintExtractor:
    def extract(self, df):
        constraints = {}

        # Example: budget constraint from data
        if "Sales" in df.columns:
            constraints["max_sales"] = df["Sales"].max()

        if "Profit" in df.columns:
            constraints["min_profit"] = 0  # no loss allowed

        return constraints
