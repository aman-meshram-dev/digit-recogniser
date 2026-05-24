import streamlit as st
from streamlit_drawable_canvas import st_canvas

# =========================================
# CANVAS SECTION
# =========================================


def render_canvas():
    """
    Renders a drawable canvas for users to draw digits.
    """

    st.markdown(
        """
        <div class='section-title'>
            ✏️ Draw a Digit
        </div>
        """,
        unsafe_allow_html=True
    )

    # Create canvas
    canvas_result = st_canvas(
        fill_color="white",
        stroke_width=4,
        stroke_color="black",
        background_color="white",
        height=300,
        width=300,
        drawing_mode="freedraw",
        key="canvas"
    )

    return canvas_result