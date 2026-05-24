import numpy as np

# =========================================
# UTILITY FUNCTIONS
# =========================================


def normalize_prediction(prediction):
    """
    Convert model prediction array to readable format.
    """
    return prediction[0].tolist()


def format_confidence(confidence):
    """
    Format confidence as a percentage string.
    """
    return f"{confidence:.2f}%"