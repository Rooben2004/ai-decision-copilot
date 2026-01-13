from flask import Flask, render_template, request
import pandas as pd
import os
import time
import threading
import requests

# Import your existing logic
from core.data_profiler import DataProfiler
from core.decision_schema import DecisionSchema
from core.decision_framer import DecisionFramer
from core.ambiguity_detector import AmbiguityDetector
from core.question_agent import QuestionAgent
from core.constraint_extractor import ConstraintExtractor
from core.option_generator import OptionGenerator
from core.constraint_validator import ConstraintValidator
from core.simulation_engine import SimulationEngine
from core.scenario_analyzer import ScenarioAnalyzer
from core.decision_scorer import DecisionScorer
from core.decision_optimizer import DecisionOptimizer
from core.explanation_engine import ExplanationEngine
from core.confidence_estimator import ConfidenceEstimator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        file = request.files["file"]
        df = pd.read_csv(file, encoding="latin1")

        # ---- Run your pipeline ----
        profiler = DataProfiler(df)
        profile = profiler.profile()

        schema = DecisionSchema()
        schema = DecisionFramer(profile).frame(schema)

        schema.constraints = ConstraintExtractor().extract(df)
        schema = OptionGenerator().generate(schema)
        schema.options = ConstraintValidator().validate(schema.options, schema.constraints)

        base_profit = df["Profit"].mean() if "Profit" in df.columns else 100000
        simulator = SimulationEngine(iterations=300)
        analyzer = ScenarioAnalyzer()

        sim_rows = []
        for option in schema.options:
            stats = analyzer.analyze(simulator.simulate(option, base_profit))
            sim_rows.append({
                "option": option,
                "expected": round(stats["expected_value"], 2),
                "risk": round(stats["risk"], 2),
                "worst_case": round(stats["worst_case"], 2)
            })

        sim_df = pd.DataFrame(sim_rows)

        scorer = DecisionScorer()
        sim_df["score"] = sim_df.apply(
            lambda r: scorer.score(r["expected"], r["risk"]), axis=1
        )

        ranked = sim_df.sort_values(by="score", ascending=False)
        best = ranked.iloc[0]

        explanation = ExplanationEngine().explain(
            ranked.rename(columns={
                "option": "Option",
                "expected": "Expected Profit",
                "risk": "Risk",
                "worst_case": "Worst Case",
                "score": "Decision Score"
            })
        )

        confidence = ConfidenceEstimator().estimate(best["expected"], best["risk"])

        result = {
        # Final decision
        "best_option": best["option"],
        "confidence": confidence,
        "explanation": explanation,

        # Tables
        "ranked": ranked.to_dict(orient="records"),
        "simulation": sim_df.to_dict(orient="records"),

        # Options
        "options": schema.options,

        # Metadata
        "num_rows": df.shape[0],
        "num_cols": df.shape[1]
    }


    return render_template("index.html", result=result)
def ping_flask():
    while True:
        try:
            # Get the current URL from the environment or use a default
            url = "https://ai-decision-copilot-wczx.onrender.com"  # Replace with your actual Render URL
            response = requests.get(url, timeout=5)  # Add timeout
            print(f"Ping sent! Status: {response.status_code}")
        except Exception as e:
            print(f"Warning: Error pinging: {e}")
        time.sleep(840)  
if __name__ == "__main__":
    app.run(debug=True)
