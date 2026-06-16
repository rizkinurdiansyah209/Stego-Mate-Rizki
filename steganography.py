import cv2
import numpy as np


EOF_MARKER = "1111111111111110"


def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)


def binary_to_text(binary):
    chars = []

    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]

        if len(byte) == 8:
            chars.append(chr(int(byte, 2)))

    return ''.join(chars)


def embed_sequential(img, secret_data):

    binary_data = text_to_binary(secret_data) + EOF_MARKER

    flat = img.flatten()

    if len(binary_data) > len(flat):
        raise ValueError("Pesan terlalu besar!")

    for i, bit in enumerate(binary_data):
        flat[i] = (flat[i] & 254) | int(bit)

    return flat.reshape(img.shape)


def extract_sequential(img):

    flat = img.flatten()

    binary_data = ""

    for pixel in flat:
        binary_data += str(pixel & 1)

        if binary_data.endswith(EOF_MARKER):
            binary_data = binary_data[:-16]
            break

    return binary_to_text(binary_data)


def embed_random(img, secret_data, key):

    binary_data = text_to_binary(secret_data) + EOF_MARKER

    flat = img.flatten()

    if len(binary_data) > len(flat):
        raise ValueError("Pesan terlalu besar!")

    seed = sum(ord(c) for c in key)

    np.random.seed(seed)

    indices = np.arange(len(flat))
    np.random.shuffle(indices)

    for i, bit in enumerate(binary_data):

        idx = indices[i]

        flat[idx] = (flat[idx] & 254) | int(bit)

    return flat.reshape(img.shape)


def extract_random(img, key):

    flat = img.flatten()

    seed = sum(ord(c) for c in key)

    np.random.seed(seed)

    indices = np.arange(len(flat))
    np.random.shuffle(indices)

    binary_data = ""

    for idx in indices:

        binary_data += str(flat[idx] & 1)

        if binary_data.endswith(EOF_MARKER):
            binary_data = binary_data[:-16]
            break

    return binary_to_text(binary_data)