import streamlit as st
from components.header import render_header
from components.canvas_section import render_canvas
from components.prediction_card import render_prediction_card
from core.preprocess import preprocess_image
from core.predictor import predict_digit, load_model

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Digit Recognizer",
    page_icon="🔢",
    layout="wide"
)

# Load CSS
with open("assets/style.css") as css_file:
    st.markdown(
        f"<style>{css_file.read()}</style>",
        unsafe_allow_html=True
    )

# Load model
model = load_model()

# =========================================
# HEADER
# =========================================

render_header()

# =========================================
# MAIN LAYOUT
# =========================================

left, right = st.columns([1.2, 0.8])

# =========================================
# DRAWING CANVAS
# =========================================

with left:

    canvas_result = render_canvas()

# =========================================
# PREDICTION
# =========================================

with right:

    if canvas_result.image_data is not None:

        processed = preprocess_image(
            canvas_result.image_data
        )

        if processed is not None:

            input_img, preview = processed

            prediction, digit, confidence = predict_digit(
                model,
                input_img
            )

            render_prediction_card(
                digit=digit,
                confidence=confidence,
                prediction=prediction,
                preview=preview
            )

        else:

            st.markdown(
                """
                <div class='empty-card'>
                    Draw a digit to begin prediction
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.markdown(
            """
            <div class='empty-card'>
                Draw a digit to begin prediction
            </div>
            """,
            unsafe_allow_html=True
        )