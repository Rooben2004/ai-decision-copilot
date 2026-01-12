class ExplanationEngine:
    def explain(self, ranked_df):
        best = ranked_df.iloc[0]
        second = ranked_df.iloc[1]

        explanation = {
            "recommended_decision": best["Option"],
            "why_best": (
                f"The option '{best['Option']}' offers the best balance between "
                f"expected profit ({round(best['Expected Profit'], 2)}) "
                f"and risk ({round(best['Risk'], 2)})."
            ),
            "why_not_others": (
                f"The next best alternative '{second['Option']}' "
                f"either has higher risk or lower overall decision score."
            ),
            "risk_note": (
                f"In the worst-case scenario, this option could result in "
                f"approximately {round(best['Worst Case'], 2)} profit."

            )
        }

        return explanation
