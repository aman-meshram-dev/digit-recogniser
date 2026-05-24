import numpy as np
import cv2
from PIL import Image

# =========================================
# PREPROCESS IMAGE
# =========================================


def preprocess_image(image_data):
    """
    Preprocess the drawn image for model prediction.
    Converts to grayscale, applies thresholding, crops, and resizes to 28x28.
    """

    if image_data is None:
        return None

    # Convert RGBA to grayscale
    img = cv2.cvtColor(
        image_data,
        cv2.COLOR_RGBA2GRAY
    )

    # Invert colors (white background, black digit)
    img = cv2.bitwise_not(img)

    # Apply threshold
    _, thresh = cv2.threshold(
        img,
        127,
        255,
        cv2.THRESH_BINARY
    )

    # Find coordinates
    coords = cv2.findNonZero(thresh)

    if coords is None:
        return None

    # Bounding box
    x, y, w, h = cv2.boundingRect(coords)

    cropped = thresh[y:y+h, x:x+w]

    # Preserve ratio
    h2, w2 = cropped.shape

    if h2 > w2:

        new_h = 20

        new_w = int(
            w2 * (20 / h2)
        )

    else:

        new_w = 20

        new_h = int(
            h2 * (20 / w2)
        )

    resized = cv2.resize(
        cropped,
        (new_w, new_h)
    )

    # 28x28 canvas
    canvas = np.zeros(
        (28, 28),
        dtype=np.uint8
    )

    x_offset = (28 - new_w) // 2
    y_offset = (28 - new_h) // 2

    canvas[
        y_offset:y_offset+new_h,
        x_offset:x_offset+new_w
    ] = resized

    # Blur
    canvas = cv2.GaussianBlur(
        canvas,
        (3, 3),
        0
    )

    # Normalize
    normalized = canvas.astype(
        "float32"
    ) / 255.0

    # Reshape for CNN
    final = normalized.reshape(
        1,
        28,
        28,
        1
    )

    return final, canvas