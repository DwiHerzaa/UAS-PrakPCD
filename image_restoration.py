import streamlit as st
import cv2
import numpy as np
from scipy.signal import wiener
import matplotlib.pyplot as plt

# ===============================
# Fungsi Noise & Filtering
# ===============================

def add_salt_pepper_noise(image, prob=0.02):
    noisy = image.copy()
    rand = np.random.rand(*image.shape)
    noisy[rand < prob] = 0
    noisy[rand > 1 - prob] = 255
    return noisy

def mean_filter(image, k=3):
    return cv2.blur(image, (k, k))

def median_filter(image, k=3):
    return cv2.medianBlur(image, k)

def wiener_filter(image, k=5):
    result = wiener(image, (k, k))
    return np.uint8(result)

# ===============================
# Streamlit UI
# ===============================

st.set_page_config(page_title="PCD - Noise Filtering", layout="wide")
st.title("Restorasi Citra Digital (Noise Filtering)")
st.write("Mean Filter, Median Filter, dan Wiener Filter")

uploaded_file = st.file_uploader(
    "Upload Citra (jpg/png/tif)", type=["jpg", "png", "jpeg", "tif", "tiff"]
)

if uploaded_file is not None:
    # Baca citra
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img_color = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    
    # Buat kolom untuk layout yang lebih rapi
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Cek apakah gambar berwarna atau grayscale
        if len(img_color.shape) == 3:
            # Gambar berwarna, tampilkan versi asli dan konversi ke grayscale
            img_color_rgb = cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB)
            st.subheader("Citra Asli (Berwarna)")
            st.image(img_color_rgb)
            
            # Konversi ke grayscale untuk processing
            img = cv2.cvtColor(img_color, cv2.COLOR_BGR2GRAY)
            st.subheader("Citra Grayscale (untuk processing)")
            st.image(img)
        else:
            # Sudah grayscale
            img = img_color
            st.subheader("Citra Asli")
            st.image(img)

    # Parameter noise
    st.sidebar.header("Pengaturan Noise")
    noise_level = st.sidebar.selectbox(
        "Tingkat Noise",
        ("Rendah (2%)", "Sedang (5%)", "Tinggi (10%)")
    )
    
    # Mapping ke nilai probabilitas
    noise_map = {
        "Rendah (2%)": 0.02,
        "Sedang (5%)": 0.05,
        "Tinggi (10%)": 0.10
    }
    noise_prob = noise_map[noise_level]

    noisy_img = add_salt_pepper_noise(img, noise_prob)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.subheader("Citra dengan Noise")
        st.image(noisy_img)

    # Pilih filter
    st.sidebar.header("Metode Filtering")
    filter_type = st.sidebar.selectbox(
        "Pilih Filter",
        ("Mean Filter", "Median Filter", "Wiener Filter")
    )

    # Kernel size tergantung filter (Median hanya ganjil, yang lain bisa genap)
    if filter_type == "Median Filter":
        kernel_option = st.sidebar.selectbox("Ukuran Kernel", ("3x3", "5x5", "9x9", "15x15"))
    else:
        kernel_option = st.sidebar.selectbox("Ukuran Kernel", ("3x3", "5x5", "10x10", "15x15"))
    
    kernel_size = int(kernel_option.split("x")[0])

    if filter_type == "Mean Filter":
        restored = mean_filter(noisy_img, kernel_size)

    elif filter_type == "Median Filter":
        restored = median_filter(noisy_img, kernel_size)

    elif filter_type == "Wiener Filter":
        restored = wiener_filter(noisy_img, kernel_size)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.subheader("Hasil Restorasi")
        st.image(restored)

    # ===============================
    # Analisis Sederhana 
    # ===============================

    def mse(img1, img2):
        return np.mean((img1 - img2) ** 2)

    def psnr(img1, img2):
        mse_val = mse(img1, img2)
        if mse_val == 0:
            return 100
        return 20 * np.log10(255.0 / np.sqrt(mse_val))

    st.subheader("Analisis Kualitas Citra")
    st.write(f"**MSE:** {mse(img, restored):.2f}")
    st.write(f"**PSNR:** {psnr(img, restored):.2f} dB")

else:
    st.info("Silakan upload citra untuk memulai.")

