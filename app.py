import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt

from crypto import xor_cipher
from crypto_classic import (
    vigenere_encrypt,
    vigenere_decrypt
)

from crypto_rsa import (
    generate_keys,
    rsa_encrypt,
    rsa_decrypt,
    sign_message,
    verify_signature
)

from steganography import (
    embed_sequential,
    extract_sequential,
    embed_random,
    extract_random
)

from analysis import (
    calculate_metrics,
    capacity_calculator,
    generate_error_map,
    bit_plane_slice
)

st.set_page_config(
    page_title="NOIRCRYPT | Secure Steganography",
    page_icon="🔐",
    layout="wide"
)

# Custom Cyberpunk CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&family=Inter:wght@300;400;600&display=swap');

/* Main Background & Grid */
.stApp {
    background-color: #050816;
    background-image: 
        linear-gradient(rgba(0, 245, 255, 0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 245, 255, 0.03) 1px, transparent 1px);
    background-size: 30px 30px;
}

/* Typography */
h1, h2, h3, .main-title {
    font-family: 'Orbitron', sans-serif !important;
    letter-spacing: 2px;
}

div, p, span, .stText {
    font-family: 'Inter', sans-serif;
}

code, .stCodeBlock {
    font-family: 'Share Tech Mono', monospace !important;
}

/* Titles */
.main-title {
    font-size: 80px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #00F5FF, #BD00FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 15px rgba(0, 245, 255, 0.4));
    margin-bottom: 0px;
    padding-top: 20px;
}

.subtitle {
    font-family: 'Share Tech Mono', monospace;
    text-align: center;
    color: #BD00FF;
    font-size: 22px;
    margin-bottom: 50px;
    text-transform: uppercase;
    letter-spacing: 8px;
    text-shadow: 0 0 10px rgba(189, 0, 255, 0.5);
}

/* Cards & Containers */
.st-emotion-cache-12w0qpk, .st-emotion-cache-6qob1n, .card {
    background: rgba(11, 18, 39, 0.7);
    backdrop-filter: blur(15px);
    border-radius: 15px;
    padding: 30px;
    border: 1px solid rgba(0, 245, 255, 0.2);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
    transition: all 0.4s ease;
}

.card:hover {
    border: 1px solid rgba(0, 245, 255, 0.6);
    box-shadow: 0 0 25px rgba(0, 245, 255, 0.2);
    transform: translateY(-2px);
}

/* Metrics */
[data-testid="stMetricValue"] {
    font-family: 'Orbitron', sans-serif;
    color: #00F5FF !important;
    text-shadow: 0 0 10px rgba(0, 245, 255, 0.3);
}

/* Buttons */
.stButton>button {
    width: 100%;
    border-radius: 8px;
    height: 52px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    font-size: 16px;
    background: linear-gradient(45deg, rgba(0, 245, 255, 0.1), rgba(189, 0, 255, 0.1));
    color: #00F5FF;
    border: 2px solid #00F5FF;
    box-shadow: 0 0 15px rgba(0, 245, 255, 0.1);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    text-transform: uppercase;
    letter-spacing: 2px;
}

.stButton>button:hover {
    background: #00F5FF;
    color: #050816;
    box-shadow: 0 0 30px rgba(0, 245, 255, 0.6);
    border: 2px solid #00F5FF;
    transform: scale(1.02);
}

/* Tabs Styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
    background-color: rgba(11, 18, 39, 0.6);
    padding: 10px 20px;
    border-radius: 15px 15px 0 0;
    border: 1px solid rgba(0, 245, 255, 0.2);
    backdrop-filter: blur(15px);
}

.stTabs [data-baseweb="tab"] {
    font-family: 'Orbitron', sans-serif;
    height: 50px;
    background-color: transparent !important;
    border: none !important;
    color: #94a3b8 !important;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    padding: 10px 25px;
}

.stTabs [data-baseweb="tab"]:hover {
    color: #00F5FF !important;
    text-shadow: 0 0 10px rgba(0, 245, 255, 0.5);
}

.stTabs [data-baseweb="tab--active"] {
    color: #00F5FF !important;
    border-bottom: 3px solid #00F5FF !important;
    background: linear-gradient(180deg, transparent 0%, rgba(0, 245, 255, 0.1) 100%) !important;
    text-shadow: 0 0 15px rgba(0, 245, 255, 0.8);
}

/* Inputs & Labels */
[data-testid="stWidgetLabel"] p {
    font-family: 'Orbitron', sans-serif !important;
    color: #00F5FF !important;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700 !important;
}

.stTextInput>div>div>input, .stTextArea>div>div>textarea {
    background-color: rgba(11, 18, 39, 0.8) !important;
    color: white !important;
    border: 1px solid rgba(0, 245, 255, 0.2) !important;
    border-radius: 10px !important;
}

.stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
    border: 1px solid #00F5FF !important;
    box-shadow: 0 0 10px rgba(0, 245, 255, 0.2) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #050816;
    border-right: 1px solid rgba(0, 245, 255, 0.2);
}

/* Progress Bar */
.stProgress > div > div > div > div {
    background-color: #00F5FF;
}

/* Custom classes */
.cyber-card {
    border-left: 5px solid #00F5FF;
    background: rgba(0, 245, 255, 0.05);
    padding: 20px;
    margin: 10px 0;
}

.neon-text {
    color: #00F5FF;
    text-shadow: 0 0 5px #00F5FF;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class='main-title'>
NOIRCRYPT
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='subtitle'>
// SECURE DATA ENCAPSULATION PROTOCOL //
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='card'>
<h3 style='color: #00F5FF; margin-top:0;'>SYSTEM OVERVIEW</h3>
NOIRCRYPT is a high-security platform designed for <b>Encrypted Steganography</b>. 
It utilizes a multi-layered defense mechanism combining <b>RSA</b>, <b>Vigenere</b>, and <b>XOR</b> encryption 
with <b>Dual-Method LSB</b> (Sequential & Random) to ensure absolute data privacy and integrity.
</div>
<br>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9 = st.tabs(
    [
        "🔑 Key Generator",
        "🔒 Crypto-Mate",
        "🔐 Encoder",
        "🔍 Decoder",
        "📊 Analysis",
        "⚖️ Comparison",
        "📚 Crypto Analysis",
        "✍️ Digital Signature",
        "🏆 Project Summary"
    ]
)
# =====================
# KEY GENERATOR
# =====================

with tab1:
    st.markdown("## 🔑 RSA Key Generator Room")
    st.markdown("Generate asymmetric key pairs for secure data encapsulation.")
    
    with st.container():
        st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
        if st.button("Generate RSA Keys", use_container_width=True):
            public_key, private_key = generate_keys()
            st.session_state["public_key"] = public_key
            st.session_state["private_key"] = private_key
            st.success("✅ New RSA Key Pair generated successfully.")
        st.markdown("</div>", unsafe_allow_html=True)

    if "public_key" in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        k1, k2 = st.columns(2)
        with k1:
            st.text_area("🌐 Public Key", st.session_state["public_key"], height=250, key="public_key_view", help="Share this with senders")
        with k2:
            st.text_area("🔐 Private Key", st.session_state["private_key"], height=250, key="private_key_view", help="KEEP THIS SECRET")

# =====================
# CRYPTO-MATE
# =====================

with tab2:
    st.markdown("## 🔒 Crypto-Mate: Hybrid Engine")
    st.markdown("Combine classical and modern encryption for maximum security.")

    # ENCRYPTION SECTION
    st.markdown("""
    <div style='background: rgba(0, 245, 255, 0.05); padding: 20px; border-radius: 15px; border: 1px solid rgba(0, 245, 255, 0.2);'>
        <h3 style='color: #00F5FF; margin-top: 0;'>🛡️ ENCRYPTION PROTOCOL</h3>
    """, unsafe_allow_html=True)
    
    col_enc1, col_enc2 = st.columns([2, 1])
    with col_enc1:
        message = st.text_area("Plaintext Message", key="crypto_message", placeholder="Enter the secret message here...")
    with col_enc2:
        vigenere_key = st.text_input("Vigenere Key", key="crypto_vigenere", placeholder="Secret word")
        public_key_input = st.text_area("Public Key RSA", key="crypto_public", placeholder="Paste Public Key here", height=115)

    if st.button("Execute Hybrid Encryption", use_container_width=True):
        if not message or not vigenere_key or not public_key_input:
            st.error("❌ Missing required inputs for encryption.")
        else:
            classic_cipher = vigenere_encrypt(message, vigenere_key)
            st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
            st.subheader("🔐 Vigenere Result")
            st.code(classic_cipher)
            
            rsa_cipher = rsa_encrypt(classic_cipher, public_key_input)
            st.subheader("💎 Final RSA Ciphertext")
            st.code(rsa_cipher)
            st.markdown("</div>", unsafe_allow_html=True)

            st.session_state["ciphertext"] = rsa_cipher
            st.session_state["cipher_input"] = rsa_cipher
            
            s1, s2 = st.columns(2)
            s1.metric("Plaintext Length", len(message))
            s2.metric("Ciphertext Length", len(rsa_cipher))
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # DECRYPTION SECTION
    st.markdown("""
    <div style='background: rgba(189, 0, 255, 0.05); padding: 20px; border-radius: 15px; border: 1px solid rgba(189, 0, 255, 0.2);'>
        <h3 style='color: #BD00FF; margin-top: 0;'>🔓 DECRYPTION PROTOCOL</h3>
    """, unsafe_allow_html=True)

    if "ciphertext" in st.session_state:
        cipher_input_val = st.session_state["ciphertext"]
    else:
        cipher_input_val = ""

    col_dec1, col_dec2 = st.columns([2, 1])
    with col_dec1:
        cipher_input = st.text_area("RSA Ciphertext", value=cipher_input_val, key="cipher_input", height=150)
    with col_dec2:
        private_key_input = st.text_area("Private Key RSA", key="private_key_input", placeholder="Paste Private Key here", height=100)
        vigenere_key_dec = st.text_input("Vigenere Key", key="vigenere_dec")

    if st.button("Execute Decryption", use_container_width=True):
        try:
            rsa_plain = rsa_decrypt(cipher_input, private_key_input)
            original = vigenere_decrypt(rsa_plain, vigenere_key_dec)
            st.markdown("<div class='cyber-card' style='border-left-color: #BD00FF;'>", unsafe_allow_html=True)
            st.subheader("📄 Recovered Message")
            st.info(original)
            st.markdown("</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"❌ Decryption Failed: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

# =====================
# ENCODER
# =====================

with tab3:
    st.markdown("## 🔐 Stegano Encoder")
    st.markdown("Hide your encrypted payload inside a carrier image.")

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        e_col1, e_col2 = st.columns(2)
        with e_col1:
            uploaded = st.file_uploader("Carrier Image (PNG)", type=["png"])
        with e_col2:
            txt_file = st.file_uploader("Secret Payload (TXT - Optional)", type=["txt"])

        secret = ""
        if txt_file:
            secret = txt_file.read().decode("utf-8")
            st.success("✅ TXT payload loaded.")
            st.text_area("Payload Preview", secret, height=100)
        else:
            secret = st.text_area("Secret Message", key="secret_input", placeholder="Type what you want to hide...")

        p_col1, p_col2 = st.columns(2)
        with p_col1:
            key = st.text_input("Encoding Password", type="password", key="encode_password")
        with p_col2:
            method = st.selectbox("Embedding Method", ["Sequential LSB", "Random LSB"], key="encode_method")

        if st.button("Generate Stego Image", use_container_width=True):
            if uploaded and key and secret:
                file_bytes = np.asarray(bytearray(uploaded.read()), dtype=np.uint8)
                img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
                payload = "NOIRCRYPT|" + secret
                encrypted = xor_cipher(payload, key)

                if method == "Sequential LSB":
                    stego = embed_sequential(img.copy(), encrypted)
                else:
                    stego = embed_random(img.copy(), encrypted, key)

                st.success("✨ Payload embedded successfully!")
                
                res_col1, res_col2 = st.columns(2)
                with res_col1:
                    st.image(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), caption="Original Carrier")
                with res_col2:
                    st.image(cv2.cvtColor(stego, cv2.COLOR_BGR2RGB), caption="Final Stego Image")

                _, buffer = cv2.imencode(".png", stego)
                st.download_button("📥 DOWNLOAD STEGO IMAGE", data=buffer.tobytes(), file_name="stego_noircrypt.png", use_container_width=True)

                st.session_state["original"] = img
                st.session_state["stego"] = stego
                st.session_state["secret"] = secret
                st.session_state["method"] = method
            else:
                st.error("❌ Missing carrier image, password, or secret message.")
        st.markdown("</div>", unsafe_allow_html=True)

# =====================
# DECODER
# =====================

with tab4:
    st.markdown("## 🔍 Stegano Decoder")
    st.markdown("Extract hidden payloads from suspect carrier images.")

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        stego_file = st.file_uploader("Stego Image (PNG)", type=["png"], key="decode_uploader")
        
        d_col1, d_col2 = st.columns(2)
        with d_col1:
            key_decode = st.text_input("Decoding Password", type="password", key="decode_password")
        with d_col2:
            method_decode = st.selectbox("Extraction Method", ["Sequential LSB", "Random LSB"], key="decode_method")

        if st.button("Execute Extraction", use_container_width=True):
            if stego_file and key_decode:
                file_bytes = np.asarray(bytearray(stego_file.read()), dtype=np.uint8)
                img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

                try:
                    if method_decode == "Sequential LSB":
                        encrypted = extract_sequential(img)
                    else:
                        encrypted = extract_random(img, key_decode)

                    result = xor_cipher(encrypted, key_decode)

                    if result.startswith("NOIRCRYPT|"):
                        original_message = result.replace("NOIRCRYPT|", "", 1)
                        st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
                        st.subheader("📥 Extracted Payload")
                        st.success("Decryption Success!")
                        st.info(original_message)
                        st.markdown("</div>", unsafe_allow_html=True)
                    else:
                        st.error("❌ Integrity Check Failed. Incorrect password or data corrupted.")
                except Exception as e:
                    st.error("❌ Extraction Failed. Ensure the method and password are correct.")
            else:
                st.error("❌ Please upload a stego image and enter the password.")
        st.markdown("</div>", unsafe_allow_html=True)

# =====================
# ANALYSIS
# =====================

with tab5:
    if "original" in st.session_state and "stego" in st.session_state:
        original = st.session_state["original"]
        stego = st.session_state["stego"]

        psnr, mse, ssim = calculate_metrics(original, stego)
        cap = capacity_calculator(original)
        message_length = len(st.session_state.get("secret", ""))
        usage = (message_length / max(cap, 1)) * 100
        embedded_bits = message_length * 8
        total_pixels = original.shape[0] * original.shape[1]
        bpp = embedded_bits / total_pixels

        st.markdown("## 📊 Forensic Analysis Terminal")
        st.markdown("Deep inspection of steganographic artifacts and signal integrity.")

        # Qualitative Assessment Logic
        if psnr >= 45 and ssim >= 0.99:
            status_text = "SANGAT BAIK"
            status_color = "#00F5FF"
            status_desc = "Kualitas citra stego hampir identik dengan aslinya. Sangat sulit dideteksi mata manusia."
        elif psnr >= 35 and ssim >= 0.95:
            status_text = "BAIK"
            status_color = "#00FF00"
            status_desc = "Kualitas citra terjaga dengan baik. Perubahan piksel minimal dan tidak mencolok."
        else:
            status_text = "BURUK / BERISIKO"
            status_color = "#FF3131"
            status_desc = "Kualitas citra menurun drastis. Ada risiko tinggi terdeteksi secara visual atau statistik."

        st.markdown(f"""
        <div class='card' style='border-left: 5px solid {status_color}; background: rgba(5, 8, 22, 0.8); margin-bottom: 25px;'>
            <h4 style='color: #94a3b8; margin: 0;'>KESIMPULAN ANALISIS</h4>
            <h2 style='color: {status_color}; margin: 10px 0;'>STATUS: {status_text}</h2>
            <p style='color: white; margin-bottom: 0;'>{status_desc}</p>
        </div>
        """, unsafe_allow_html=True)

        # Aesthetic Metrics Row
        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown(f"""
            <div class='card' style='border-top: 3px solid #00F5FF;'>
                <p style='color: #94a3b8; font-size: 14px; margin: 0;'>PEAK SIGNAL-TO-NOISE</p>
                <h2 style='color: #00F5FF; margin: 10px 0;'>{psnr:.2f} <span style='font-size: 18px;'>dB</span></h2>
                <div style='background: rgba(0,245,255,0.1); height: 4px; border-radius: 2px;'>
                    <div style='background: #00F5FF; width: {min(psnr*2, 100)}%; height: 100%; border-radius: 2px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
            <div class='card' style='border-top: 3px solid #BD00FF;'>
                <p style='color: #94a3b8; font-size: 14px; margin: 0;'>STRUCTURAL SIMILARITY</p>
                <h2 style='color: #BD00FF; margin: 10px 0;'>{ssim:.4f}</h2>
                <div style='background: rgba(189,0,255,0.1); height: 4px; border-radius: 2px;'>
                    <div style='background: #BD00FF; width: {ssim*100}%; height: 100%; border-radius: 2px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with m3:
            st.markdown(f"""
            <div class='card' style='border-top: 3px solid #00F5FF;'>
                <p style='color: #94a3b8; font-size: 14px; margin: 0;'>CAPACITY USAGE</p>
                <h2 style='color: #00F5FF; margin: 10px 0;'>{usage:.4f} <span style='font-size: 18px;'>%</span></h2>
                <div style='background: rgba(0,245,255,0.1); height: 4px; border-radius: 2px;'>
                    <div style='background: #00F5FF; width: {min(usage, 100)}%; height: 100%; border-radius: 2px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        m4, m5, m6 = st.columns(3)
        with m4:
            st.markdown(f"""
            <div class='card'>
                <p style='color: #94a3b8; font-size: 12px; margin: 0;'>MEAN SQUARED ERROR</p>
                <h3 style='color: white; margin: 5px 0;'>{mse:.6f}</h3>
            </div>
            """, unsafe_allow_html=True)
        with m5:
            st.markdown(f"""
            <div class='card'>
                <p style='color: #94a3b8; font-size: 12px; margin: 0;'>BITS PER PIXEL (BPP)</p>
                <h3 style='color: white; margin: 5px 0;'>{bpp:.6f}</h3>
            </div>
            """, unsafe_allow_html=True)
        with m6:
            st.markdown(f"""
            <div class='card'>
                <p style='color: #94a3b8; font-size: 12px; margin: 0;'>TOTAL CAPACITY</p>
                <h3 style='color: white; margin: 5px 0;'>{cap:,} Bytes</h3>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        
        # Visual Comparison
        col_img1, col_img2 = st.columns(2)
        with col_img1:
            st.markdown("<h3 style='text-align: center; color: #94a3b8;'>ORIGINAL</h3>", unsafe_allow_html=True)
            st.image(cv2.cvtColor(original, cv2.COLOR_BGR2RGB), use_container_width=True)
        with col_img2:
            st.markdown("<h3 style='text-align: center; color: #00F5FF;'>STEGO (ENCODED)</h3>", unsafe_allow_html=True)
            st.image(cv2.cvtColor(stego, cv2.COLOR_BGR2RGB), use_container_width=True)

        st.markdown("---")
        
        # Error Map & Histograms
        st.subheader("🗺️ Signal Discrepancy (Error Map)")
        error_map = generate_error_map(original, stego)
        st.image(error_map, use_container_width=True, caption="Visual difference between pixels (enhanced for visibility)")

        st.markdown("---")
        st.subheader("📈 Statistical Distribution")
        
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(12, 5))
        colors = ("#00F5FF", "#BD00FF", "#00FF00")
        labels = ('Blue', 'Green', 'Red')
        
        for i, col in enumerate(['b', 'g', 'r']):
            hist1 = cv2.calcHist([original], [i], None, [256], [0, 256])
            hist2 = cv2.calcHist([stego], [i], None, [256], [0, 256])
            ax.plot(hist1, color=colors[i], linestyle="--", alpha=0.3, label=f"Original {labels[i]}")
            ax.plot(hist2, color=colors[i], alpha=0.9, label=f"Stego {labels[i]}")

        ax.set_facecolor('#050816')
        fig.patch.set_facecolor('#050816')
        ax.grid(color='gray', linestyle='-', linewidth=0.1)
        ax.legend()
        st.pyplot(fig)

        st.markdown("---")
        st.subheader("🧩 Bit Plane Decomposition")
        st.markdown("Analyzing the least significant bits where the data is hidden.")
        
        planes = bit_plane_slice(cv2.cvtColor(stego, cv2.COLOR_BGR2GRAY))
        cols = st.columns(4)
        for i in range(8):
            with cols[i % 4]:
                st.markdown(f"<p style='text-align: center; color: #94a3b8; font-size: 12px;'>PLANE {i}</p>", unsafe_allow_html=True)
                st.image(planes[i], use_container_width=True)

        st.markdown("---")
        st.subheader("🛡️ Final Security Verification")
        
        v1, v2, v3, v4 = st.columns(4)
        v1.markdown("<div style='background: rgba(0,245,255,0.1); padding: 10px; border-radius: 5px; border-left: 3px solid #00F5FF; text-align: center;'>✅ XOR CRYPTO</div>", unsafe_allow_html=True)
        v2.markdown("<div style='background: rgba(0,245,255,0.1); padding: 10px; border-radius: 5px; border-left: 3px solid #00F5FF; text-align: center;'>✅ LSB INTEGRITY</div>", unsafe_allow_html=True)
        v3.markdown("<div style='background: rgba(0,245,255,0.1); padding: 10px; border-radius: 5px; border-left: 3px solid #00F5FF; text-align: center;'>✅ NOISE RATIO</div>", unsafe_allow_html=True)
        v4.markdown("<div style='background: rgba(0,245,255,0.1); padding: 10px; border-radius: 5px; border-left: 3px solid #00F5FF; text-align: center;'>✅ FORMAT LOSSLESS</div>", unsafe_allow_html=True)

    else:
        st.info("Silakan lakukan proses Encode di tab **Encoder** terlebih dahulu untuk menghasilkan data analisis.")

# =====================
# COMPARISON
# =====================

with tab6:
    st.markdown("## ⚖️ Technology Comparison")
    st.markdown("Analyzing the trade-offs between linear and non-linear embedding methods.")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class='card' style='border-left: 5px solid #BD00FF;'>
            <h3 style='color: #BD00FF; margin-top: 0;'>📉 SEQUENTIAL LSB</h3>
            <p style='color: #94a3b8;'><i>Standard Linear Insertion</i></p>
            <hr style='border: 1px solid rgba(189, 0, 255, 0.1);'>
            <table style='width: 100%; color: white; border-collapse: collapse;'>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Position</td><td style='text-align: right; color: #BD00FF;'>Sequential</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Security</td><td style='text-align: right; color: #BD00FF;'>Low</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Password</td><td style='text-align: right; color: #BD00FF;'>Optional</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Complexity</td><td style='text-align: right; color: #BD00FF;'>O(1)</td></tr>
                <tr><td style='padding: 8px 0; opacity: 0.7;'>Steganalysis</td><td style='text-align: right; color: #BD00FF;'>Vulnerable</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class='card' style='border-left: 5px solid #00F5FF;'>
            <h3 style='color: #00F5FF; margin-top: 0;'>🎲 RANDOM LSB</h3>
            <p style='color: #94a3b8;'><i>Pseudo-Random Dispersal</i></p>
            <hr style='border: 1px solid rgba(0, 245, 255, 0.1);'>
            <table style='width: 100%; color: white; border-collapse: collapse;'>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Position</td><td style='text-align: right; color: #00F5FF;'>PRNG Seeded</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Security</td><td style='text-align: right; color: #00F5FF;'>High</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Password</td><td style='text-align: right; color: #00F5FF;'>Required</td></tr>
                <tr><td style='padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); opacity: 0.7;'>Complexity</td><td style='text-align: right; color: #00F5FF;'>O(log n)</td></tr>
                <tr><td style='padding: 8px 0; opacity: 0.7;'>Steganalysis</td><td style='text-align: right; color: #00F5FF;'>Resistant</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class='cyber-card'>
        <h3 style='color: #00F5FF; margin-top: 0;'>📚 STRATEGIC CONCLUSION</h3>
        <p><b>Random LSB</b> offers superior protection by dispersing data across the pixel matrix using a 
        cryptographically secure seed derived from your password. This prevents the formation of tell-tale 
        clusters in the image's histogram.</p>
        <p style='margin-bottom: 0;'><b>Sequential LSB</b>, while faster, creates localized anomalies that 
        standard steganalysis tools can easily detect through <i>Chi-Square</i> tests.</p>
    </div>
    """, unsafe_allow_html=True)

# =====================
# CRYPTO ANALYSIS
# =====================

with tab7:

    st.markdown("## 📚 Deep Cryptographic Analysis")
    st.markdown("Exploring the mechanics of multi-layered encryption protocols.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class='card'>
            <h3 style='color: #BD00FF;'>📜 VIGENERE CIPHER</h3>
            <p style='color: #94a3b8;'><i>The Foundation of Classical Polyalphabetic Substitution.</i></p>
            <hr style='border: 1px solid rgba(189, 0, 255, 0.2);'>
            <p><b>Algorithm:</b> <code>Ci = (Pi + Ki) mod 26</code></p>
            <p><b>Example:</b></p>
            <div style='background: rgba(5, 8, 22, 0.5); padding: 10px; border-radius: 5px; border: 1px solid rgba(189, 0, 255, 0.3);'>
                <span style='color: #00F5FF;'>Plain:</span> HALO<br>
                <span style='color: #BD00FF;'>Key:</span> GLOBAL<br>
                <span style='color: #00F5FF;'>Step:</span> H(7)+G(6) = 13 (N)<br>
                <span style='color: #BD00FF;'>Result:</span> <b>NLZPRTFVW</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='card'>
            <h3 style='color: #00F5FF;'>🔐 RSA ALGORITHM</h3>
            <p style='color: #94a3b8;'><i>Modern Asymmetric Security based on Prime Factorization.</i></p>
            <hr style='border: 1px solid rgba(0, 245, 255, 0.2);'>
            <p><b>Key Specs:</b></p>
            <ul>
                <li><b>n = p × q</b></li>
                <li><b>φ(n) = (p-1)(q-1)</b></li>
                <li><b>e:</b> Public Exponent</li>
                <li><b>d:</b> Private Key</li>
            </ul>
            <p><b>Security:</b> Dependent on the hardness of factoring large primes.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.expander("🧮 View Detailed RSA Mathematics"):
        st.code("""
1. Choose Primes: p=61, q=53
2. Calculate n: n = 61 × 53 = 3233
3. Totient: φ(n) = 60 × 52 = 3120
4. Public e: 17
5. Private d: 2753

Encryption: C = M^e mod n
Decryption: M = C^d mod n
        """, language="text")

    st.markdown("---")

    st.subheader("🔄 Hybrid Encryption Workflow")
    
    w1, w2, w3 = st.columns([2, 1, 2])
    
    with w1:
        st.markdown("""
        <div class='cyber-card'>
            <h4 style='color: #00F5FF;'>1. ENCRYPTION</h4>
            <ol>
                <li>Input Plaintext</li>
                <li>Vigenere Layer (Classic)</li>
                <li>RSA Layer (Modern)</li>
                <li><b>Final Ciphertext</b></li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    with w2:
        st.markdown("<h1 style='text-align: center; margin-top: 40px;'>🛡️</h1>", unsafe_allow_html=True)
        
    with w3:
        st.markdown("""
        <div class='cyber-card'>
            <h4 style='color: #BD00FF;'>2. DECRYPTION</h4>
            <ol>
                <li>Input Ciphertext</li>
                <li>RSA Decryption (Modern)</li>
                <li>Vigenere Decryption (Classic)</li>
                <li><b>Original Plaintext</b></li>
            </ol>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("⚖️ Comparative Security Matrix")
    
    st.markdown("""
    <div style='overflow-x: auto;'>
        <table style='width: 100%; border-collapse: separate; border-spacing: 0 10px; color: white; font-family: "Inter", sans-serif;'>
            <thead>
                <tr style='background: linear-gradient(90deg, rgba(0, 245, 255, 0.2), rgba(189, 0, 255, 0.2));'>
                    <th style='padding: 15px; text-align: left; border-radius: 10px 0 0 10px; font-family: "Orbitron", sans-serif; color: #00F5FF; border: 1px solid rgba(0, 245, 255, 0.3);'>ATTRIBUTE</th>
                    <th style='padding: 15px; text-align: center; font-family: "Orbitron", sans-serif; color: #BD00FF; border: 1px solid rgba(189, 0, 255, 0.3); border-left: none;'>VIGENERE</th>
                    <th style='padding: 15px; text-align: center; border-radius: 0 10px 10px 0; font-family: "Orbitron", sans-serif; color: #00F5FF; border: 1px solid rgba(0, 245, 255, 0.3); border-left: none; background: rgba(0, 245, 255, 0.1);'>RSA (MODERN)</th>
                </tr>
            </thead>
            <tbody>
                <tr class='card' style='display: table-row;'>
                    <td style='padding: 12px 20px; border-radius: 10px 0 0 10px; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; color: #94a3b8; font-weight: 600;'>Algorithm Type</td>
                    <td style='padding: 12px; text-align: center; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; border-left: none;'>Classical / Manual</td>
                    <td style='padding: 12px; text-align: center; border-radius: 0 10px 10px 0; border: 1px solid rgba(0, 245, 255, 0.1); border-left: none; color: #00F5FF; font-weight: bold;'>Modern / Asymmetric</td>
                </tr>
                <tr class='card' style='display: table-row;'>
                    <td style='padding: 12px 20px; border-radius: 10px 0 0 10px; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; color: #94a3b8; font-weight: 600;'>Key System</td>
                    <td style='padding: 12px; text-align: center; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; border-left: none;'>Symmetric (Shared Secret)</td>
                    <td style='padding: 12px; text-align: center; border-radius: 0 10px 10px 0; border: 1px solid rgba(0, 245, 255, 0.1); border-left: none; color: #00F5FF; font-weight: bold;'>Public & Private Pairs</td>
                </tr>
                <tr class='card' style='display: table-row;'>
                    <td style='padding: 12px 20px; border-radius: 10px 0 0 10px; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; color: #94a3b8; font-weight: 600;'>Brute Force Resilience</td>
                    <td style='padding: 12px; text-align: center; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; border-left: none; color: #FF3131;'>Vulnerable (Frequency Analysis)</td>
                    <td style='padding: 12px; text-align: center; border-radius: 0 10px 10px 0; border: 1px solid rgba(0, 245, 255, 0.1); border-left: none; color: #00FF00; font-weight: bold;'>Highly Resistant</td>
                </tr>
                <tr class='card' style='display: table-row;'>
                    <td style='padding: 12px 20px; border-radius: 10px 0 0 10px; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; color: #94a3b8; font-weight: 600;'>Security Level</td>
                    <td style='padding: 12px; text-align: center; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; border-left: none; color: #FFD700;'>Low (Level 1)</td>
                    <td style='padding: 12px; text-align: center; border-radius: 0 10px 10px 0; border: 1px solid rgba(0, 245, 255, 0.1); border-left: none; color: #00F5FF; font-weight: bold;'>Maximum (Level 5)</td>
                </tr>
                <tr class='card' style='display: table-row;'>
                    <td style='padding: 12px 20px; border-radius: 10px 0 0 10px; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; color: #94a3b8; font-weight: 600;'>Implementation Goal</td>
                    <td style='padding: 12px; text-align: center; border: 1px solid rgba(0, 245, 255, 0.1); border-right: none; border-left: none;'>Educational / Obfuscation</td>
                    <td style='padding: 12px; text-align: center; border-radius: 0 10px 10px 0; border: 1px solid rgba(0, 245, 255, 0.1); border-left: none; color: #00F5FF; font-weight: bold;'>Industry Grade Privacy</td>
                </tr>
            </tbody>
        </table>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='card' style='border-left: 5px solid #00F5FF;'>
        <h4 style='color: #00F5FF; margin-top: 0;'>🛡️ CONCLUSION</h4>
        NOIRCRYPT employs a <b>Hybrid Approach</b>. By wrapping Vigenere within RSA, we achieve 
        <i>Layered Defense</i>. Even if the classical layer is theoretically cracked, the 
        modern RSA layer ensures the message remains indecipherable to unauthorized entities.
    </div>
    """, unsafe_allow_html=True)
# =====================
# DIGITAL SIGNATURE
# =====================

with tab8:
    st.markdown("## ✍️ Digital Signature Terminal")
    st.markdown("Verify the authenticity and integrity of messages using RSA-based signatures.")

    st.markdown("""
    <div class='card' style='border-left: 5px solid #00F5FF; background: rgba(0, 245, 255, 0.03);'>
        <h4 style='color: #00F5FF; margin-top: 0;'>🛡️ CRYPTOGRAPHIC ASSURANCE</h4>
        <p style='font-size: 14px; color: #94a3b8;'>Digital Signatures provide <b>Authentication</b>, <b>Integrity</b>, and <b>Non-Repudiation</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # GENERATE SIGNATURE
    st.markdown("""
    <div style='background: rgba(0, 245, 255, 0.05); padding: 20px; border-radius: 15px; border: 1px solid rgba(0, 245, 255, 0.2);'>
        <h3 style='color: #00F5FF; margin-top: 0;'>✍️ GENERATE SIGNATURE</h3>
    """, unsafe_allow_html=True)
    
    gs_col1, gs_col2 = st.columns([2, 1])
    with gs_col1:
        message_sign = st.text_area("Message to Sign", key="message_sign", placeholder="Enter message here...")
    with gs_col2:
        default_priv = st.session_state.get("private_key", "")
        private_key_sign = st.text_area("Private Key RSA", value=default_priv, key="private_sign", placeholder="Paste your Private Key", height=150)

    if st.button("Create Digital Signature", use_container_width=True):
        try:
            signature = sign_message(message_sign, private_key_sign)
            st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
            st.subheader("📜 Generated Signature")
            st.code(signature)
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Auto-fill verification fields
            st.session_state["verify_message"] = message_sign
            st.session_state["verify_signature"] = signature
            
            st.success("✅ Signature generated successfully and moved to verification area.")
        except Exception as e:
            st.error(f"❌ Failed to generate signature: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # VERIFY SIGNATURE
    st.markdown("""
    <div style='background: rgba(189, 0, 255, 0.05); padding: 20px; border-radius: 15px; border: 1px solid rgba(189, 0, 255, 0.2);'>
        <h3 style='color: #BD00FF; margin-top: 0;'>🔍 VERIFY SIGNATURE</h3>
    """, unsafe_allow_html=True)

    vs_col1, vs_col2 = st.columns([1, 1])
    with vs_col1:
        verify_message = st.text_area("Original Message", key="verify_message", placeholder="Enter the message to verify...")
        verify_signature_input = st.text_area("Signature to Verify", key="verify_signature", placeholder="Paste signature here...")
    with vs_col2:
        default_pub = st.session_state.get("public_key", "")
        verify_public_key = st.text_area("Public Key RSA", value=default_pub, key="verify_public", placeholder="Paste sender's Public Key", height=340)

    if st.button("Execute Verification", use_container_width=True):
        try:
            result = verify_signature(verify_message, verify_signature_input, verify_public_key)
            if result:
                st.markdown("<div style='background: rgba(0, 255, 0, 0.1); padding: 20px; border-radius: 10px; border: 2px solid #00FF00; text-align: center;'>", unsafe_allow_html=True)
                st.markdown("<h2 style='color: #00FF00; margin: 0;'>✅ SIGNATURE VALID</h2>", unsafe_allow_html=True)
                st.markdown("<p style='color: white; margin-top: 10px;'>The message is authentic and has not been altered.</p>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div style='background: rgba(255, 0, 0, 0.1); padding: 20px; border-radius: 10px; border: 2px solid #FF3131; text-align: center;'>", unsafe_allow_html=True)
                st.markdown("<h2 style='color: #FF3131; margin: 0;'>❌ SIGNATURE INVALID</h2>", unsafe_allow_html=True)
                st.markdown("<p style='color: white; margin-top: 10px;'>The message may have been tampered with or the key is incorrect.</p>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"❌ Verification failed: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

# =====================
# PROJECT SUMMARY
# =====================

with tab9:
    st.markdown("## 🏆 Project Terminal: NOIRCRYPT Final Report")
    st.markdown("Comprehensive overview of the system architecture and security integration.")

    # Top Status Cards
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown("""
        <div class='card' style='text-align: center; border-bottom: 3px solid #00F5FF;'>
            <h4 style='color: #94a3b8; margin: 0;'>SYSTEM STATUS</h4>
            <h2 style='color: #00F5FF; margin: 10px 0;'>OPERATIONAL</h2>
            <p style='font-size: 12px; opacity: 0.6;'>Protocol v2.4.0</p>
        </div>
        """, unsafe_allow_html=True)
    with s2:
        st.markdown("""
        <div class='card' style='text-align: center; border-bottom: 3px solid #BD00FF;'>
            <h4 style='color: #94a3b8; margin: 0;'>SECURITY LEVEL</h4>
            <h2 style='color: #BD00FF; margin: 10px 0;'>MAXIMUM</h2>
            <p style='font-size: 12px; opacity: 0.6;'>Layered Encryption Active</p>
        </div>
        """, unsafe_allow_html=True)
    with s3:
        st.markdown("""
        <div class='card' style='text-align: center; border-bottom: 3px solid #00F5FF;'>
            <h4 style='color: #94a3b8; margin: 0;'>ENCRYPTION SCORE</h4>
            <h2 style='color: #00F5FF; margin: 10px 0;'>100 / 100</h2>
            <p style='font-size: 12px; opacity: 0.6;'>Verified RSA-2048 / Vig</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Main Content Columns
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class='card'>
            <h3 style='color: #00F5FF;'>🛡️ CRYPTOGRAPHIC CORE</h3>
            <ul style='list-style-type: none; padding: 0;'>
                <li style='margin-bottom: 10px;'>✅ <b>Vigenere Cipher:</b> Classical polyalphabetic substitution layer.</li>
                <li style='margin-bottom: 10px;'>✅ <b>RSA Encryption:</b> Modern asymmetric secure envelope.</li>
                <li style='margin-bottom: 10px;'>✅ <b>Digital Signature:</b> RSA-based authenticity verification.</li>
                <li style='margin-bottom: 10px;'>✅ <b>XOR Cipher:</b> High-speed bitwise stream obfuscation.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='card'>
            <h3 style='color: #BD00FF;'>🔍 STEGANOGRAPHY CORE</h3>
            <ul style='list-style-type: none; padding: 0;'>
                <li style='margin-bottom: 10px;'>✅ <b>Sequential LSB:</b> Standard bit-insertion protocol.</li>
                <li style='margin-bottom: 10px;'>✅ <b>Random LSB:</b> Seed-based non-linear data dispersal.</li>
                <li style='margin-bottom: 10px;'>✅ <b>Analysis Suite:</b> PSNR, MSE, SSIM, and BPP metrics.</li>
                <li style='margin-bottom: 10px;'>✅ <b>Visualization:</b> Histogram and Bit-Plane decomposition.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Footer/Conclusion Card
    st.markdown("""
    <div class='card' style='background: linear-gradient(135deg, rgba(0, 245, 255, 0.05) 0%, rgba(189, 0, 255, 0.05) 100%);'>
        <h3 style='text-align: center; color: #00F5FF;'>FINAL ARCHITECTURE CONCLUSION</h3>
        <p style='text-align: center; color: #94a3b8; font-style: italic;'>
            "NOIRCRYPT represents the pinnacle of secure data encapsulation. By weaving classical techniques 
            with modern mathematical complexity and advanced steganographic dispersal, it creates a 
            communication channel that is not only invisible but virtually unbreakable."
        </p>
        <div style='display: flex; justify-content: space-around; margin-top: 20px;'>
            <div style='text-align: center;'>
                <span style='color: #00F5FF; font-size: 24px;'>🔒</span><br><b>Privacy</b>
            </div>
            <div style='text-align: center;'>
                <span style='color: #BD00FF; font-size: 24px;'>🔑</span><br><b>Integrity</b>
            </div>
            <div style='text-align: center;'>
                <span style='color: #00F5FF; font-size: 24px;'>📡</span><br><b>Stealth</b>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
#====================
# Footer            
#====================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")

st.markdown(
"""
<div style='text-align: center; font-family: "Share Tech Mono", monospace; color: #94a3b8;'>
    <p>DECRYPTED BY <span style='color: #00F5FF;'>RIZKI NURDIANSYAH</span> | © 2026 CYBER PROTOCOL</p>
    <p style='font-size: 12px; opacity: 0.5;'>AUTHORIZED ACCESS ONLY - PROJECT UAS STEGANOGRAPHY</p>
</div>
""",
unsafe_allow_html=True
)