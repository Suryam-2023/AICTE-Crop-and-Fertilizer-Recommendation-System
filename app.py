"""
app.py - Main Streamlit Application
AI-Based Crop & Fertilizer Recommendation System
"""

import time
import streamlit as st

from model import load_model, predict_crop, predict_proba_top3
from utils import (
    get_fertilizer,
    get_guidance,
    format_input_for_model,
    validate_inputs,
)

# ─────────────────────────────────────────────
# Page configuration
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Crop & Fertilizer Recommendation System Advisor",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* Google Font */
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Header gradient strip */
    .hero-block {
        background: linear-gradient(135deg, #1a4731 0%, #2d7a4f 60%, #5aaa72 100%);
        border-radius: 16px;
        padding: 2.2rem 2.6rem;
        margin-bottom: 1.6rem;
        color: white;
    }
    .hero-block h1 {
        font-family: 'DM Serif Display', serif;
        font-size: 2.4rem;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.5px;
    }
    .hero-block p {
        opacity: 0.88;
        font-size: 1.05rem;
        margin: 0;
    }

    /* Stat pill */
    .stat-pill {
        display: inline-block;
        background: rgba(255,255,255,0.18);
        border: 1px solid rgba(255,255,255,0.35);
        border-radius: 50px;
        padding: 4px 14px;
        font-size: 0.82rem;
        margin-top: 0.8rem;
        margin-right: 6px;
        color: white;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: #0e1117;
    }
    [data-testid="stSidebar"] h2 {
        font-family: 'DM Serif Display', serif;
        color: #1a4731;
        font-size: 1.3rem;
    }

    /* Result cards */
    .result-card {
        background: #fofaf4;
        border: 1px solid #2d7a4f;
        border-radius: 14px;
        padding: 1.5rem 1.8rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(45,122,79,0.08);
    }
    .result-card h3 {
        font-family: 'DM Serif Display', serif;
        color: #1a4731;
        font-size: 1.2rem;
        margin-top: 0;
        margin-bottom: 0.5rem;
    }
    .result-card .value {
        font-size: 1.55rem;
        font-weight: 700;
        color: #2d7a4f;
    }

    /* Guidance card */
    .guidance-card {
        background: #1a1f2b;
        border-left: 5px solid #2d7a4f;
        border-radius: 0 12px 12px 0;
        padding: 1.2rem 1.5rem;
        margin-bottom: 0.85rem;
    }
    .guidance-card .label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #2d7a4f;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .guidance-card .content {
        color: #f0faf4;
        font-size: 0.97rem;
    }

    /* Probability bar */
    .prob-row {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 8px;
    }
    .prob-label { width: 110px; font-size: 0.88rem; color: #f0faf4; }
    .prob-bar-bg {
        flex: 1; background: #e8f5ed; border-radius: 6px; height: 10px; overflow: hidden;
    }
    .prob-bar-fill {
        height: 100%; border-radius: 6px;
        background: linear-gradient(90deg, #2d7a4f, #5aaa72);
    }
    .prob-pct { font-size: 0.85rem; font-weight: 600; color: #f0faf4; width: 44px; text-align: right; }

    /* Divider */
    .custom-divider {
        height: 2px;
        background: linear-gradient(90deg, #2d7a4f22, #5aaa7288, #2d7a4f22);
        border: none;
        margin: 1.5rem 0;
        border-radius: 4px;
    }

    /* Success banner */
    .success-banner {
        background: linear-gradient(90deg, #1a4731, #2d7a4f);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 12px;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1.2rem;
        display: flex;
        align-items: center;
        gap: 10px;
    }


    /* Streamlit overrides */
    div[data-testid="stNumberInput"] label { font-weight: 600; color: #5aaa72; }
    .stButton>button {
        background: linear-gradient(135deg, #1a4731, #2d7a4f) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.3px !important;
        width: 100%;
        transition: opacity 0.2s;
    }
    .stButton>button:hover { opacity: 0.88 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Hero header
# ─────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-block">
        <h1>🌾 Crop & Fertilizer Recommendation System Advisor</h1>
        <p>Enter your soil & environment data to receive an instant crop recommendation,
           fertilizer guidance, and a complete grow plan.</p>
        <span class="stat-pill">🌱 22 Crops</span>
        <span class="stat-pill">🧪 AI-Powered</span>
        <span class="stat-pill">📋 Grow Plans Included</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Sidebar — Input panel
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧪 Soil & Environment Data")
    st.caption("Adjust the sliders or type exact values.")

    st.markdown("### 🌿 Soil Nutrients (kg/ha)")
    n = st.number_input("Nitrogen (N)",        min_value=0.0,  max_value=140.0, value=50.0,  step=1.0, help="Available nitrogen in soil (kg/ha)")
    p = st.number_input("Phosphorus (P)",      min_value=5.0,  max_value=145.0, value=50.0,  step=1.0, help="Available phosphorus in soil (kg/ha)")
    k = st.number_input("Potassium (K)",       min_value=5.0,  max_value=205.0, value=50.0,  step=1.0, help="Available potassium in soil (kg/ha)")

    st.markdown("### 🌡️ Environmental Conditions")
    temp     = st.number_input("Temperature (°C)",  min_value=8.0,  max_value=44.0,  value=25.0, step=0.5)
    humidity = st.number_input("Humidity (%)",       min_value=14.0, max_value=100.0, value=70.0, step=1.0)
    ph       = st.number_input("Soil pH",            min_value=3.5,  max_value=9.5,   value=6.5,  step=0.1, help="Soil pH (acidic 3.5 → alkaline 9.5)")
    rainfall = st.number_input("Rainfall (mm/month)",min_value=20.0, max_value=300.0, value=100.0,step=5.0)

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("🔍  Get Recommendation")

# ─────────────────────────────────────────────
# Main panel — before prediction
# ─────────────────────────────────────────────
if not predict_btn:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**Step 1 — Enter Data**\n\nFill in soil nutrients (N, P, K), temperature, humidity, pH, and monthly rainfall in the sidebar.")
    with col2:
        st.info("**Step 2 — Click Predict**\n\nOur Random Forest model, trained on agronomic profiles for 22 crops, will instantly analyse your inputs.")
    with col3:
        st.info("**Step 3 — Get Your Plan**\n\nReceive the recommended crop, the right fertilizer, and a complete grow guide tailored to your conditions.")

    st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
    st.markdown("#### 📌 Input Summary (current values)")
    col_a, col_b, col_c, col_d = st.columns(4)
    col_a.metric("N (kg/ha)",   f"{n:.0f}")
    col_b.metric("P (kg/ha)",   f"{p:.0f}")
    col_c.metric("K (kg/ha)",   f"{k:.0f}")
    col_d.metric("Temperature", f"{temp:.1f} °C")
    col_e, col_f, col_g, _ = st.columns(4)
    col_e.metric("Humidity",    f"{humidity:.0f}%")
    col_f.metric("Soil pH",     f"{ph:.1f}")
    col_g.metric("Rainfall",    f"{rainfall:.0f} mm")

# ─────────────────────────────────────────────
# Main panel — prediction
# ─────────────────────────────────────────────
if predict_btn:
    # Validate inputs
    is_valid, err_msg = validate_inputs(n, p, k, temp, humidity, ph, rainfall)
    if not is_valid:
        st.error(f"⚠️ Invalid input — {err_msg}")
        st.stop()

    # Load model & predict
    with st.spinner("🌱 Analysing your soil profile …"):
        time.sleep(0.6)   # subtle UX delay for spinner visibility
        bundle     = load_model()
        features   = format_input_for_model(n, p, k, temp, humidity, ph, rainfall)
        crop       = predict_crop(features, bundle)
        top3       = predict_proba_top3(features, bundle)
        fertilizer = get_fertilizer(crop)
        guidance   = get_guidance(crop)

    # ── Success banner
    st.markdown(
        f"""<div class="success-banner">
              ✅ &nbsp; Recommendation ready for your soil profile!
            </div>""",
        unsafe_allow_html=True,
    )

    # ── Top results row
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f"""<div class="result-card">
                  <h3>🌱 Recommended Crop</h3>
                  <div class="value">{crop.title()}</div>
                  <div style="color:#f0faf4;margin-top:6px;font-size:0.88rem;">
                    Best match for your soil & climate profile
                  </div>
                </div>""",
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""<div class="result-card">
                  <h3>🧪 Recommended Fertilizer</h3>
                  <div class="value" style="font-size:1.15rem;">{fertilizer}</div>
                  <div style="color:#f0faf4;margin-top:6px;font-size:0.88rem;">
                    Tailored to {crop.title()} nutrient demands
                  </div>
                </div>""",
            unsafe_allow_html=True,
        )

    # ── Model confidence
    st.markdown("#### 📊 Model Confidence")
    for name, prob in top3:
        bar_width = f"{prob*100:.0f}%"
        is_top = name == crop
        label_style = "font-weight:700;" if is_top else ""
        st.markdown(
            f"""<div class="prob-row">
                  <div class="prob-label" style="{label_style}">{name.title()}</div>
                  <div class="prob-bar-bg">
                    <div class="prob-bar-fill" style="width:{bar_width};"></div>
                  </div>
                  <div class="prob-pct">{prob*100:.0f}%</div>
                </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)

    # ── Grow guide
    st.markdown(
        f"""<h2 style='font-family:"DM Serif Display",serif;color:#1a4731;margin-bottom:0.8rem;'>
              🌿 Grow Guide — {crop.title()}
            </h2>
            <p style='color:#f0faf4;margin-top:0;'>Everything you need to know to grow this crop successfully.</p>""",
        unsafe_allow_html=True,
    )

    guide_items = [
        ("💧 Watering Schedule",          "watering"),
        ("🧪 Fertilizer Application",     "fertilizer"),
        ("⏱️ Growth Duration",            "duration"),
        ("🌿 Care Tips",                  "care_tips"),
        ("🌍 Climate Suitability",        "climate"),
    ]

    col_g1, col_g2 = st.columns(2)
    for i, (label, key) in enumerate(guide_items):
        target_col = col_g1 if i % 2 == 0 else col_g2
        with target_col:
            st.markdown(
                f"""<div class="guidance-card">
                      <div class="label">{label}</div>
                      <div class="content">{guidance[key]}</div>
                    </div>""",
                unsafe_allow_html=True,
            )

    # ── Input echo
    with st.expander("🔎 View your input values"):
        col_e1, col_e2, col_e3, col_e4 = st.columns(4)
        col_e1.metric("N (kg/ha)",    f"{n:.0f}")
        col_e2.metric("P (kg/ha)",    f"{p:.0f}")
        col_e3.metric("K (kg/ha)",    f"{k:.0f}")
        col_e4.metric("Temp (°C)",    f"{temp:.1f}")
        col_e5, col_e6, col_e7, _ = st.columns(4)
        col_e5.metric("Humidity (%)", f"{humidity:.0f}")
        col_e6.metric("Soil pH",      f"{ph:.1f}")
        col_e7.metric("Rainfall (mm)",f"{rainfall:.0f}")
