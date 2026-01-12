from datetime import datetime

class DecisionLogger:
    def log(self, option, confidence, risk_weight):
        return {
            "timestamp": datetime.now().isoformat(),
            "recommended_option": option,
            "confidence": confidence,
            "risk_weight": risk_weight
        }
