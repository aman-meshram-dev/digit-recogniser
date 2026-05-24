import streamlit as st
from components.probability_chart import render_probability_chart

# =========================================
# PREDICTION CARD
# =========================================


def render_prediction_card(
    digit,
    confidence,
    prediction,
    preview
):

    st.markdown(
        """
        <div class='section-title'>
            🚀 AI Prediction
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class='result-card'>
        """,
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1])

    # =====================================
    # LEFT
    # =====================================

    with left:

        st.image(
            preview,
            width=220,
            clamp=True,
            caption="Processed Digit"
        )

    # =====================================
    # RIGHT
    # =====================================

    with right:

        st.markdown(
            f"""
            <div class='prediction-digit'>
                {digit}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class='prediction-confidence'>
                {confidence:.2f}% Confidence
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        </div>
        """,
        unsafe_allow_html=True
    )

    render_probability_chart(prediction)