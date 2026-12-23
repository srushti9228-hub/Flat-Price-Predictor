import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Flat Price Predictor",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

MODEL_PATH = Path(__file__).parent / "room_price.joblib"

# ---------------------------------------------------------
# Styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 8% 5%, rgba(121, 90, 255, .13), transparent 28%),
          radial-gradient(circle at 95% 15%, rgba(0, 199, 190, .12), transparent 25%),
          #f6f7fb;
    }
    .block-container { padding-top: 2.2rem; max-width: 1180px; }
    .hero {
        padding: 2.1rem 2.2rem;
        border-radius: 24px;
        color: white;
        background: linear-gradient(115deg, #171b3b 0%, #343a78 58%, #5367c9 100%);
        box-shadow: 0 18px 45px rgba(37, 45, 100, .18);
        margin-bottom: 1.4rem;
    }
    .hero-kicker {
        color: #bfc8ff; font-size: .78rem; letter-spacing: .16em;
        font-weight: 800; text-transform: uppercase;
    }
    .hero h1 { color: white; font-size: clamp(2rem, 4vw, 3.1rem); margin: .45rem 0 .5rem; }
    .hero p { color: #e2e6ff; font-size: 1.03rem; margin: 0; max-width: 720px; }
    .panel {
        background: white; border: 1px solid #e8eaf2; border-radius: 20px;
        padding: 1.35rem 1.5rem; box-shadow: 0 8px 26px rgba(31, 42, 80, .045);
    }
    .section-label {
        color: #6b7190; font-size: .76rem; font-weight: 800;
        letter-spacing: .12em; text-transform: uppercase;
    }
    .metric-card {
        background: white; border: 1px solid #e8eaf2; border-radius: 18px;
        padding: 1.05rem 1.2rem; min-height: 108px;
    }
    .metric-name { color: #777d96; font-size: .82rem; font-weight: 600; }
    .metric-value { color: #20264b; font-size: 1.65rem; font-weight: 800; margin-top: .25rem; }
    .result-card {
        background: linear-gradient(135deg, #e9fff9, #f1f5ff);
        border: 1px solid #ccefe7; border-radius: 20px; padding: 1.5rem;
    }
    .result-number { color: #142c50; font-size: clamp(2.1rem, 4vw, 3rem); font-weight: 800; }
    .muted { color: #777d96; }
    div.stButton > button {
        width: 100%; border: 0; border-radius: 12px; padding: .78rem 1rem;
        color: white; font-weight: 800;
        background: linear-gradient(100deg, #6558e8, #367de8);
        box-shadow: 0 8px 18px rgba(77, 95, 220, .2);
    }
    div.stButton > button:hover { color: white; border: 0; filter: brightness(1.06); }
    [data-testid="stNumberInput"] input { border-radius: 10px; }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
      <div class="hero-kicker">Machine Learning • Regression</div>
      <h1>Find your flat's estimated price. 🏡</h1>
      <p>Enter a few property details and get an instant price estimate powered by a
      Linear Regression model.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Model loading
# ---------------------------------------------------------
@st.cache_resource
def load_model(path):
    return joblib.load(path)

if not MODEL_PATH.exists():
    st.error("Model file not found: `room_price.joblib`")
    st.markdown(
        """
        **Add your dumped model to the same folder as `app.py`.**

        Your notebook's final cell saves it with:
        ```python
        joblib.dump(model, "room_price.joblib")
        ```
        Run that cell, then place `room_price.joblib` beside `app.py` and refresh this page.
        """
    )
    st.stop()

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Could not load the model. Check that `room_price.joblib` is a valid joblib file. Details: {exc}")
    st.stop()

# ---------------------------------------------------------
# Main layout
# ---------------------------------------------------------
left, right = st.columns([1.05, 0.95], gap="large")

with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">01 / Property details</div>', unsafe_allow_html=True)
    st.subheader("Tell us about the flat")
    area = st.number_input(
        "Area (square feet)",
        min_value=100,
        max_value=10000,
        value=1000,
        step=50,
        help="Enter the flat's built-up or carpet area in square feet, using the same convention as your dataset.",
    )
    bedrooms = st.number_input(
        "Number of bedrooms",
        min_value=1,
        max_value=20,
        value=2,
        step=1,
    )
    st.caption("The model uses two features: Area_sqft and Bedrooms.")
    predict_clicked = st.button("✨ Predict flat price", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">02 / Your estimate</div>', unsafe_allow_html=True)
    st.subheader("Prediction")
    st.markdown(
        """
        <div style="padding: 1.2rem 0 .7rem;">
          <div style="font-size:3rem;">📍</div>
          <div style="font-weight:800;font-size:1.12rem;color:#252b50;">Ready when you are</div>
          <div class="muted" style="margin-top:.35rem;">Your estimated property value will appear here.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if predict_clicked:
        try:
            input_data = pd.DataFrame(
                [[area, bedrooms]],
                columns=["Area_sqft", "Bedrooms"],
            )
            prediction = float(model.predict(input_data)[0])
            st.markdown(
                f"""
                <div class="result-card">
                  <div class="section-label">Estimated flat price</div>
                  <div class="result-number">₹ {prediction:,.2f} Lakhs</div>
                  <div class="muted">Based on the area and bedroom count entered.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.success("Prediction generated successfully.")
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")
            st.info("Confirm that the dumped model was trained using Area_sqft and Bedrooms in this order.")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# Model information
# ---------------------------------------------------------
st.write("")
st.markdown("### How this prediction works")
m1, m2, m3 = st.columns(3)
with m1:
    st.markdown('<div class="metric-card"><div class="metric-name">MODEL TYPE</div><div class="metric-value">Linear Regression</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="metric-card"><div class="metric-name">INPUT FEATURES</div><div class="metric-value">2</div><div class="muted">Area + bedrooms</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="metric-card"><div class="metric-name">PREDICTION UNIT</div><div class="metric-value">₹ Lakhs</div></div>', unsafe_allow_html=True)

st.caption(
    "Note: This is a machine-learning estimate based on the training dataset, not an official valuation. "
    "Actual flat prices can vary with location, age, amenities, floor, and market conditions."
)
