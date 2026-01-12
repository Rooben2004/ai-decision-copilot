class DecisionOptimizer:
    def choose_best(self, decision_table):
        sorted_df = decision_table.sort_values(
            by="Decision Score",
            ascending=False
        )
        return sorted_df
