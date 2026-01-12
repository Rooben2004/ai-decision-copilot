class AssumptionTracker:
    def list_assumptions(self):
        return [
            "Historical profit represents future performance",
            "Risk is modeled as random variation (normal distribution)",
            "All options affect profit independently",
            "User-provided answers are accurate",
            "External market shocks are not modeled"
        ]
