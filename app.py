import streamlit as st
from utils.predict import predict_stress

st.set_page_config(page_title="Stress Detector", layout="centered")

# ---- Custom CSS ----
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #dbeafe, #fef9c3);
    }

    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #1e3a8a;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #374151;
        margin-bottom: 20px;
    }

    .stTextArea textarea {
        border-radius: 12px;
        border: 2px solid #93c5fd;
        padding: 10px;
    }

    .stButton button {
        background-color: #2563eb;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }

    .result-card {
        padding: 20px;
        border-radius: 15px;
        margin-top: 20px;
        color: white;
        font-weight: 500;
    }

    .stress {
        background: linear-gradient(135deg, #ef4444, #dc2626);
    }

    .no-stress {
        background: linear-gradient(135deg, #22c55e, #16a34a);
    }

    .tips {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        margin-top: 15px;
        color: #111827;
    }
    </style>
""", unsafe_allow_html=True)

# ---- Header ----
st.markdown('<div class="title">🧠 AI Stress Detector</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Understand your stress level from text & get helpful suggestions</div>', unsafe_allow_html=True)

# ---- Input ----
user_input = st.text_area("✍️ How are you feeling today?", height=150)

# ---- Analyze Button ----
if st.button("🔍 Analyze Now"):
    if not user_input.strip():
        st.warning("Please enter some text.")
    else:
        prediction, prob = predict_stress(user_input)

        st.markdown("---")

        # ---- Stress Detected ----
        if prediction == 1:
            st.markdown(
                f'<div class="result-card stress">⚠️ High Stress Detected<br>Confidence: {prob:.2f}</div>',
                unsafe_allow_html=True
            )
            st.progress(int(prob * 100))

            st.markdown('<div class="tips">\
            💡 <b>Suggestions:</b><br>\
            • 🧘 Try meditation or deep breathing<br>\
            • 🚶 Take a short walk<br>\
            • 📵 Reduce screen time<br>\
            • 🗣️ Talk to someone you trust<br>\
            • 😴 Get enough sleep\
            </div>', unsafe_allow_html=True)

        # ---- No Stress ----
        else:
            st.markdown(
                f'<div class="result-card no-stress">✅ You seem relaxed<br>Confidence: {prob:.2f}</div>',
                unsafe_allow_html=True
            )
            st.progress(int((1 - prob) * 100))

            st.markdown('<div class="tips">\
            🌿 <b>Keep it up:</b><br>\
            • 😊 Maintain a healthy routine<br>\
            • 🏃 Stay active<br>\
            • 🧘 Continue mindfulness<br>\
            • 🎯 Focus on hobbies you enjoy\
            </div>', unsafe_allow_html=True)

        # ---- Disclaimer ----
        st.markdown("---")
        st.caption("⚠️ This is an AI-based estimation and not a medical diagnosis.")