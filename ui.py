import streamlit as st
import pandas as pd
from pathlib import Path

# ---- CORE IMPORTS ----
from core.data_profiler import DataProfiler
from core.decision_schema import DecisionSchema
from core.decision_framer import DecisionFramer
from core.ambiguity_detector import AmbiguityDetector
from core.question_agent import QuestionAgent
from core.context_memory import ContextMemory
from core.constraint_extractor import ConstraintExtractor
from core.option_generator import OptionGenerator
from core.constraint_validator import ConstraintValidator
from core.simulation_engine import SimulationEngine
from core.scenario_analyzer import ScenarioAnalyzer
from core.decision_scorer import DecisionScorer
from core.decision_optimizer import DecisionOptimizer
from core.explanation_engine import ExplanationEngine
from core.counterfactual_engine import CounterfactualEngine
from core.confidence_estimator import ConfidenceEstimator
from core.assumption_tracker import AssumptionTracker
from core.decision_logger import DecisionLogger
import base64

def load_video_background(video_path):
    video_bytes = open(video_path, "rb").read()
    encoded_video = base64.b64encode(video_bytes).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: transparent;
        }}

        .video-bg {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            overflow: hidden;
        }}

        .video-bg video {{
            width: 100%;
            height: 100%;
            object-fit: cover;
        }}
        </style>

        <div class="video-bg">
            <video autoplay loop muted playsinline>
                <source src="data:video/mp4;base64,{encoded_video}" type="video/mp4">
            </video>
        </div>
        """,
        unsafe_allow_html=True
    )

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="AI Decision Copilot",
    layout="wide",
    initial_sidebar_state="collapsed"
)
load_video_background("assets/space_bg.mp4")

# -------------------------------------------------
# SPACE + GLASSMORPHISM CSS
# -------------------------------------------------
def load_css(bg_image_path):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: url("{bg_image_path}") no-repeat center center fixed;
            background-size: cover;
        }}

        .glass {{
            background: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border-radius: 20px;
            padding: 28px;
            margin-bottom: 28px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
        }}

        h1, h2, h3 {{
            color: #ffffff;
            text-shadow: 0 0 14px rgba(173, 216, 230, 0.7);
        }}

        p, label, div {{
            color: #eaeaea;
            font-size: 16px;
        }}

        .stButton > button {{
            background: linear-gradient(135deg, #6e8efb, #a777e3);
            color: white;
            border-radius: 14px;
            border: none;
            padding: 10px 26px;
            font-weight: 600;
            box-shadow: 0 0 18px rgba(167, 119, 227, 0.6);
        }}

        input {{
            background: rgba(255,255,255,0.18) !important;
            color: white !important;
            border-radius: 10px !important;
            border: 1px solid rgba(255,255,255,0.3) !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("🌌 AI Decision Copilot")
st.caption("Navigate uncertainty. Decide with confidence.")

# -------------------------------------------------
# FILE UPLOAD (GLASS CARD)
# -------------------------------------------------
st.markdown('<div class="glass">', unsafe_allow_html=True)
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])
st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# MAIN PIPELINE
# -------------------------------------------------
if uploaded_file:
    df = pd.read_csv(uploaded_file, encoding="latin1")

    # DATA PREVIEW
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("📊 Uploaded Data Preview")
    st.dataframe(df.head())
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 1 – DATA PROFILE
    profiler = DataProfiler(df)
    profile = profiler.profile()
    profile_df = pd.DataFrame(profile).T
    profile_df_ui = profile_df.drop(columns=["sample_values"], errors="ignore")

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("📊 Data Profile")
    st.dataframe(profile_df_ui)
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 1 – FRAMING
    schema = DecisionSchema()
    schema = DecisionFramer(profile).frame(schema)

    # PHASE 2 – QUESTIONS
    ambiguities = AmbiguityDetector(profile).detect()
    questions = QuestionAgent().generate_questions(ambiguities)

    if not questions:
        questions = [
            "What should be the primary objective: maximize profit, minimize risk, or balance both?"
        ]

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("❓ AI Clarification Questions")
    memory = ContextMemory()
    for q in questions:
        ans = st.text_input(q)
        if ans:
            memory.store(q, ans)
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 3 – OPTIONS & CONSTRAINTS
    schema.constraints = ConstraintExtractor().extract(df)
    schema = OptionGenerator().generate(schema)
    schema.options = ConstraintValidator().validate(schema.options, schema.constraints)

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("✅ Feasible Decision Options")
    st.dataframe(pd.DataFrame(schema.options, columns=["Options"]))
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 4 – SIMULATION
    base_profit = df["Profit"].mean() if "Profit" in df.columns else 100000
    simulator = SimulationEngine(iterations=500)
    analyzer = ScenarioAnalyzer()

    sim_rows = []
    for option in schema.options:
        stats = analyzer.analyze(simulator.simulate(option, base_profit))
        sim_rows.append({
            "Option": option,
            "Expected Profit": round(stats["expected_value"], 2),
            "Risk": round(stats["risk"], 2),
            "Worst Case": round(stats["worst_case"], 2)
        })

    sim_df = pd.DataFrame(sim_rows)

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("📈 What-If Simulation Results")
    st.dataframe(sim_df)
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 5 – OPTIMIZATION
    scorer = DecisionScorer(risk_weight=0.5)
    sim_df["Decision Score"] = sim_df.apply(
        lambda r: scorer.score(r["Expected Profit"], r["Risk"]),
        axis=1
    )

    ranked_df = DecisionOptimizer().choose_best(sim_df)
    best_row = ranked_df.iloc[0]

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("🏆 Ranked Decisions")
    st.dataframe(ranked_df)
    st.markdown('</div>', unsafe_allow_html=True)

    # PHASE 6 – EXPLANATION
    explanation = ExplanationEngine().explain(ranked_df)
    confidence = ConfidenceEstimator().estimate(
        best_row["Expected Profit"],
        best_row["Risk"]
    )

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("🧾 AI Recommendation")
    st.success(f"🚀 Recommended Decision: {explanation['recommended_decision']}")
    st.metric("📊 Confidence Level", f"{confidence}%")
    st.write("**Why this decision?**")
    st.write(explanation["why_best"])
    st.write("**Risk consideration**")
    st.write(explanation["risk_note"])
    st.markdown('</div>', unsafe_allow_html=True)

    # COUNTERFACTUAL
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("🔄 What Could Change This Decision?")
    st.info(CounterfactualEngine().analyze(ranked_df, risk_weight=0.5))
    st.markdown('</div>', unsafe_allow_html=True)

    # ASSUMPTIONS
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("📌 Key Assumptions")
    for a in AssumptionTracker().list_assumptions():
        st.write("•", a)
    st.markdown('</div>', unsafe_allow_html=True)

    # DECISION LOG
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.subheader("🗂 Decision Log")
    st.json(DecisionLogger().log(
        option=best_row["Option"],
        confidence=confidence,
        risk_weight=0.5
    ))
    st.markdown('</div>', unsafe_allow_html=True)

    # DOWNLOAD
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.download_button(
        "📥 Download Decision Report (CSV)",
        data=ranked_df.to_csv(index=False),
        file_name="ai_decision_report.csv",
        mime="text/csv"
    )
    st.markdown('</div>', unsafe_allow_html=True)

# LIMITATIONS
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.subheader("⚠️ Limitations & Ethics")
st.warning(
    "This AI provides decision support, not absolute truth. "
    "Results depend on data quality, assumptions, and modeled uncertainty. "
    "Human judgment is required before acting."
)
st.markdown('</div>', unsafe_allow_html=True)
