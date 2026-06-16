import cv2
import numpy as np
from skimage.metrics import peak_signal_noise_ratio
from skimage.metrics import mean_squared_error
from skimage.metrics import structural_similarity
import streamlit as st


def calculate_metrics(original, stego):

    psnr = peak_signal_noise_ratio(original, stego)

    mse = mean_squared_error(original, stego)

    ssim = structural_similarity(
        original,
        stego,
        channel_axis=2
    )

    return psnr, mse, ssim


def capacity_calculator(img):

    total_bits = img.shape[0] * img.shape[1] * img.shape[2]

    return (total_bits - 16) // 8


def generate_error_map(img1, img2):

    diff = cv2.absdiff(img1, img2)

    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY
    )

    return thresh


def bit_plane_slice(img):

    planes = []

    for i in range(8):

        plane = ((img >> i) & 1) * 255

        planes.append(plane)

    return planes

def display_payload_metric(encrypted=None, secret=None, cap=1):
    """Display payload size and embedding rate using Streamlit metric.

    encrypted: bytes-like payload (optional)
    secret: original secret data (optional, bytes-like or str)
    cap: capacity in bytes (int), default 1 to avoid division by zero
    """

    # Payload size
    try:
        payload_size = len(encrypted) if encrypted is not None else 0
    except Exception:
        payload_size = 0

    st.metric("Payload Size", f"{payload_size} chars")

    # Embedding Rate (safe handling)
    try:
        secret_len = len(secret) if secret is not None else 0
    except Exception:
        secret_len = 0

    try:
        cap_val = int(cap) if cap else 0
    except Exception:
        cap_val = 0

    if cap_val > 0:
        rate = (secret_len / cap_val) * 100
    else:
        rate = 0.0

    st.metric("Embedding Rate", f"{rate:.2f}%")