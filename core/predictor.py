import tensorflow as tf
import numpy as np
import streamlit as st

# =========================================
# LOAD MODEL
# =========================================

@st.cache_resource

def load_model():

    model = tf.keras.models.load_model(
        "digit_model.h5"
    )

    return model

# =========================================
# PREDICT
# =========================================


def predict_digit(model, input_img):

    prediction = model.predict(
        input_img,
        verbose=0
    )

    digit = int(np.argmax(prediction))

    confidence = float(
        np.max(prediction) * 100
    )

    return prediction, digit, confidence