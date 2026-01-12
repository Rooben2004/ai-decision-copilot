import pandas as pd
from core.data_profiler import DataProfiler
from core.decision_schema import DecisionSchema
from core.decision_framer import DecisionFramer
from core.ambiguity_detector import AmbiguityDetector
from core.question_agent import QuestionAgent
from core.context_memory import ContextMemory
from core.option_generator import OptionGenerator
from core.constraint_extractor import ConstraintExtractor
from core.constraint_validator import ConstraintValidator
from core.simulation_engine import SimulationEngine
from core.scenario_analyzer import ScenarioAnalyzer
from core.decision_scorer import DecisionScorer
from core.decision_optimizer import DecisionOptimizer
from core.explanation_engine import ExplanationEngine
from core.counterfactual_engine import CounterfactualEngine

# Load CSV safely
df = pd.read_csv("data/Superstore.csv", encoding="latin1")

# ---- DATA PROFILING ----
profiler = DataProfiler(df)
profile = profiler.profile()

# Convert profile dict → DataFrame
profile_df = pd.DataFrame(profile).T

print("\n📊 DATA PROFILE TABLE")
print(profile_df)

# ---- DECISION FRAMING ----
schema = DecisionSchema()
framer = DecisionFramer(profile)
schema = framer.frame(schema)

# Convert schema to DataFrame
decision_table = pd.DataFrame({
    "Category": ["Factors", "Uncertainties", "Constraints", "Objective"],
    "Values": [
        schema.factors,
        schema.uncertainties,
        schema.constraints,
        schema.objective
    ]
})

print("\n🧠 DECISION FRAME TABLE")
print(decision_table)

# Detect ambiguity
detector = AmbiguityDetector(profile)
ambiguities = detector.detect()

# Generate questions
agent = QuestionAgent()
questions = agent.generate_questions(ambiguities)

print("\n❓ AI QUESTIONS:")
for q in questions:
    print("-", q)

# Simulate user answers (temporary)
memory = ContextMemory()
for q in questions:
    memory.store(q, "To be decided by user\n")
print("\nDEBUG 1: Ambiguities detected")
print(ambiguities)

print("\nDEBUG 2: Questions generated")
print(questions)
if len(questions) == 0:
    questions.append(
        "No major ambiguity detected. What should be the primary objective: maximize profit, minimize risk, or balance both?"
    )
# Store answers
memory = ContextMemory()

for q in questions:
    memory.store(q, "To be decided by user")

print("\nDEBUG 3: Raw context dictionary")
print(memory.summary())

# Convert to table
context_df = pd.DataFrame(
    list(memory.summary().items()),
    columns=["Question", "Stored Answer"]
)

print("\n🧠 STORED CONTEXT TABLE")
print(context_df)



# ---- CONSTRAINT EXTRACTION ----
constraint_extractor = ConstraintExtractor()
constraints = constraint_extractor.extract(df)
schema.constraints = constraints

# ---- OPTION GENERATION ----
option_generator = OptionGenerator()
schema = option_generator.generate(schema)

# ---- CONSTRAINT VALIDATION ----
validator = ConstraintValidator()
valid_options = validator.validate(schema.options, schema.constraints)

schema.options = valid_options

# ---- PRINT AS TABLE ----
options_df = pd.DataFrame(schema.options, columns=["Feasible Options"])
print("\n✅ FEASIBLE DECISION OPTIONS")
print(options_df)

# ---- BASE PROFIT (simple proxy for now) ----
if "Profit" in df.columns:
    base_profit = df["Profit"].mean()
else:
    base_profit = 100000  # fallback

simulator = SimulationEngine(iterations=1000)
analyzer = ScenarioAnalyzer()

simulation_summary = []

for option in schema.options:
    results = simulator.simulate(option, base_profit)
    stats = analyzer.analyze(results)

    simulation_summary.append({
        "Option": option,
        "Expected Profit": round(stats["expected_value"], 2),
        "Risk (Std Dev)": round(stats["risk"], 2),
        "Worst Case": round(stats["worst_case"], 2)
    })

# Convert to table
simulation_df = pd.DataFrame(simulation_summary)

print("\n📈 WHAT-IF SIMULATION RESULTS")
print(simulation_df)

# ---- DECISION SCORING ----
scorer = DecisionScorer(risk_weight=0.5)

simulation_df["Decision Score"] = simulation_df.apply(
    lambda row: scorer.score(
        row["Expected Profit"],
        row["Risk (Std Dev)"]
    ),
    axis=1
)

# ---- OPTIMIZATION ----
optimizer = DecisionOptimizer()
ranked_df = optimizer.choose_best(simulation_df)

print("\n🏆 RANKED DECISION OPTIONS")
print(ranked_df)

# ---- EXPLANATION ----
explainer = ExplanationEngine()
explanation = explainer.explain(ranked_df)

print("\n🧾 DECISION EXPLANATION")
for key, value in explanation.items():
    print(f"- {key.replace('_', ' ').title()}: {value}")

# ---- COUNTERFACTUAL ----
counter = CounterfactualEngine()
counterfactual = counter.analyze(ranked_df, risk_weight=0.5)

print("\n🔄 COUNTERFACTUAL INSIGHT")
print(counterfactual)
