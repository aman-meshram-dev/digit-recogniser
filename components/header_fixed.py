import streamlit as st

# =========================================
# HEADER
# =========================================


def render_header():
    """
    Renders the application header with title and description.
    """

    st.markdown(
        """
        <div class='header'>
            <h1>🔢 Digit Recognizer</h1>
            <p>Draw a digit (0-9) on the canvas and watch the AI predict it in real-time!</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")
