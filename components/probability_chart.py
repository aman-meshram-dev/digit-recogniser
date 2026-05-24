import streamlit as st

# =========================================
# PROBABILITY CHART
# =========================================


def render_probability_chart(prediction):

    st.markdown(
        """
        <div class='probability-header'>
            📊 Prediction Analysis
        </div>
        """,
        unsafe_allow_html=True
    )

    probs = prediction[0]

    for i, prob in enumerate(probs):

        st.markdown(
            f"""
            <div class='prob-label'>
                Digit {i}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(float(prob))

        st.markdown(
            f"""
            <div class='prob-value'>
                {prob * 100:.2f}%
            </div>
            """,
            unsafe_allow_html=True
        )