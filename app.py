import streamlit as st
import numpy as np
import cv2
import base64
import matplotlib.pyplot as plt
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5, AES
from Crypto.Random import get_random_bytes
from PIL import Image  
import io

# ==============================================================================
# 🎨 UI, CUSTOM ULTRA-PREMIUM THEME (RESPONSIVE, COPY-OPTIMIZED & GLASSMORPHISM)
# ==============================================================================
st.set_page_config(page_title="Shadow-Script Pro v9.0", layout="wide")

st.markdown("""
    <style>
    /* Premium Deep Cyber Slate Palette Base */
    [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top right, #0f172a, #020617);
        color: #f1f5f9;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Elegant Sidebar Neon Accents */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #030712 0%, #0b0f19 100%) !important;
        border-right: 1px solid rgba(99, 102, 241, 0.15);
    }
    
    .sidebar-title {
        font-weight: 800;
        background: linear-gradient(135deg, #6366f1, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    /* Glassmorphism Module Cards */
    .module-card {
        background: rgba(30, 41, 59, 0.4);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 16px;
        padding: 26px;
        margin-bottom: 24px;
        box-shadow: 0 10px 40px 0 rgba(0, 0, 0, 0.4);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* SaaS Premium Glow Interactive Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
        background: linear-gradient(135deg, #4f46e5, #3730a3);
        color: #ffffff;
        border: none;
        padding: 14px 28px;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.35);
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #6366f1, #4f46e5);
        transform: translateY(-1px);
        box-shadow: 0 6px 22px rgba(79, 70, 229, 0.55);
    }

    /* Custom Styling khusus buat Download Button */
    div.stDownloadButton > button {
        width: 100% !important;
        background: linear-gradient(135deg, #059669, #047857) !important;
        color: white !important;
        border-radius: 10px !important;
        border: none !important;
        padding: 10px 20px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 12px rgba(5, 150, 105, 0.3) !important;
    }

    /* Custom Form Inputs Backdrops */
    div[data-baseweb="input"], div[data-baseweb="textarea"], div[data-baseweb="input-number"] {
        background-color: rgba(15, 23, 42, 0.7) !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        color: #f8fafc !important;
    }
    
    .stCodeBlock {
        border: 1px solid rgba(99, 102, 241, 0.2) !important;
        border-radius: 12px !important;
        background-color: rgba(3, 7, 18, 0.7) !important;
    }
    
    @keyframes flyUp {
        0% { transform: translateY(100vh) translateX(0px) scale(0.5); opacity: 1; }
        50% { transform: translateY(50vh) translateX(50px) scale(1); }
        100% { transform: translateY(-10vh) translateX(-50px) scale(0.5); opacity: 0; }
    }
    .bat-particle {
        position: fixed; z-index: 9999; pointer-events: none;
        font-size: 30px; animation: flyUp 3s linear forwards;
    }
    </style>
    """, unsafe_allow_html=True)

def trigger_bat_effect():
    bat_html = "".join([
        f'<div class="bat-particle" style="left:{np.random.randint(10, 90)}vw; animation-delay:{i*0.2}s;">🦇</div>'
        for i in range(15)
    ])
    st.markdown(bat_html, unsafe_allow_html=True)

# ==============================================================================
# 🧠 CORE ENGINE (Kriptografi Klasik, Modern & LSB Steganografi)
# ==============================================================================

# --- 1. ALGORITMA KLASIK: CAESAR CIPHER (Dengan Trace Transparansi Matematika Modulo 256) ---
def caesar_cipher_engine_with_trace(text, shift, mode="encrypt"):
    result = ""
    trace_logs = []
    
    for char in text:
        orig_ascii = ord(char)
        if mode == "encrypt":
            new_ascii = (orig_ascii + shift) % 256
            calc_str = f"'{char}' (ASCII {orig_ascii}) ➡️ ({orig_ascii} + {shift}) mod 256 = {new_ascii} ➡️ '{chr(new_ascii)}'"
        else:
            new_ascii = (orig_ascii - shift) % 256
            calc_str = f"'{char}' (ASCII {orig_ascii}) ➡️ ({orig_ascii} - {shift}) mod 256 = {new_ascii} ➡️ '{chr(new_ascii)}'"
            
        result += chr(new_ascii)
        trace_logs.append(calc_str)
        
    return result, trace_logs

# --- 2. ALGORITMA MODERN: ASYMMETRIC RSA ---
def rsa_encrypt(text, pub_key_str):
    try:
        key = RSA.import_key(pub_key_str.strip())
        cipher = PKCS1_v1_5.new(key)
        enc = cipher.encrypt(text.encode())
        return base64.b64encode(enc).decode(), True
    except Exception as e: 
        return f"Gagal Enkripsi RSA. Pastikan format Public Key valid! (Detail: {str(e)})", False

def rsa_decrypt(cipher_text, priv_key_str):
    try:
        key = RSA.import_key(priv_key_str.strip())
        cipher = PKCS1_v1_5.new(key)
        sentinel = b"DECRYPT_FAILED_WRONG_KEY_OR_METHOD"
        dec = cipher.decrypt(base64.b64decode(cipher_text.strip()), sentinel)
        if dec == sentinel:
            return "❌ ERROR CRITICAL: Private Key tidak cocok dengan Public Key yang digunakan saat mengunci pesan!", False
        return dec.decode(), True
    except Exception as e: 
        return f"❌ ERROR SYSTEM: Gagal melakukan dekripsi. Data rusak atau format kunci salah. (Detail: {str(e)})", False

# --- HYBRID CRYPTOSYSTEM FOR FILE CRYPTOR (AES-128 GCM + RSA) ---
def hybrid_encrypt_file(file_bytes, pub_key_str):
    try:
        # 1. Generate session key AES (16 bytes / 128-bit)
        aes_key = get_random_bytes(16)
        
        # 2. Enkripsi file data mentah pake AES GCM mode
        aes_cipher = AES.new(aes_key, AES.MODE_GCM)
        ciphertext, tag = aes_cipher.encrypt_and_digest(file_bytes)
        
        # 3. Bungkus kunci AES tadi pake Public Key RSA target
        rsa_key = RSA.import_key(pub_key_str.strip())
        rsa_cipher = PKCS1_v1_5.new(rsa_key)
        encrypted_aes_key = rsa_cipher.encrypt(aes_key)
        
        # 4. Satukan semua variabel ke dalam satu biner payload untuk di-download (.enc)
        # Struktur: Panjang Kunci RSA (2 bytes) + Kunci AES Terpaku + IV + Tag + Ciphertext File
        hybrid_payload = (
            len(encrypted_aes_key).to_bytes(2, byteorder='big') +
            encrypted_aes_key +
            aes_cipher.nonce +
            tag +
            ciphertext
        )
        return hybrid_payload, True
    except Exception as e:
        return f"Gagal Enkripsi File. Detail: {str(e)}", False

def hybrid_decrypt_file(payload_bytes, priv_key_str):
    try:
        # 1. Ambil panjang enkripsi kunci AES
        key_len = int.from_bytes(payload_bytes[:2], byteorder='big')
        
        # 2. Urai strukturnya kembali sesuai urutan pas enkripsi
        idx = 2
        encrypted_aes_key = payload_bytes[idx : idx + key_len]; idx += key_len
        nonce = payload_bytes[idx : idx + 16]; idx += 16
        tag = payload_bytes[idx : idx + 16]; idx += 16
        ciphertext = payload_bytes[idx:]
        
        # 3. Bongkar kunci AES pake Private Key RSA milik kita
        rsa_key = RSA.import_key(priv_key_str.strip())
        rsa_cipher = PKCS1_v1_5.new(rsa_key)
        sentinel = b"ERR"
        aes_key = rsa_cipher.decrypt(encrypted_aes_key, sentinel)
        if aes_key == sentinel:
            return "❌ ERROR CRITICAL: Otorisasi Gagal! Private Key salah atau tidak cocok.", False
            
        # 4. Dekripsi file utama menggunakan kunci AES yang berhasil dibongkar
        aes_cipher = AES.new(aes_key, AES.MODE_GCM, nonce=nonce)
        decrypted_file_bytes = aes_cipher.decrypt_and_verify(ciphertext, tag)
        return decrypted_file_bytes, True
    except Exception as e:
        return f"❌ ERROR SYSTEM: Gagal memulihkan file. File rusak atau kunci tidak valid. (Detail: {str(e)})", False

# --- 3. STEGANOGRAFI: LSB INJECTION ---
def lsb_embed(img, data, variant, seed):
    if variant == "Random LSB" and not seed: 
        return None, "Password Wajib Diisi untuk Metode Random LSB!"
        
    header = "SHADOW_V5_"
    footer = "_END_OF_SHADOW_"
    full_data = header + data + footer
    
    bin_data = "".join(format(ord(i), '08b') for i in full_data)
    data_len = len(bin_data)
    
    h, w, c = img.shape
    total_capacity = h * w * c
    
    if data_len > total_capacity: 
        return None, "Ukuran pesan terlalu besar untuk resolusi gambar ini!"
    
    stego_img = img.copy()
    
    coords = []
    for row in range(h):
        for col in range(w):
            for ch in range(c):
                coords.append((row, col, ch))
                
    if variant == "Random LSB":
        np.random.seed(sum(ord(char) for char in seed))
        np.random.shuffle(coords)
        
    for i, bit in enumerate(bin_data):
        r, col, ch = coords[i]
        stego_img[r, col, ch] = (stego_img[r, col, ch] & 0xFE) | int(bit)
        
    return stego_img, None

def lsb_extract(img, variant, seed):
    if variant == "Random LSB" and not seed:
        return "❌ ERROR: Mode Random membutuhkan password pengunci!", False
        
    h, w, c = img.shape
    coords = []
    for row in range(h):
        for col in range(w):
            for ch in range(c):
                coords.append((row, col, ch))
                
    if variant == "Random LSB":
        np.random.seed(sum(ord(char) for char in seed))
        np.random.shuffle(coords)
        
    bits = ""
    max_bits = min(32000, len(coords))
    
    for i in range(max_bits):
        r, col, ch = coords[i]
        bits += str(img[r, col, ch] & 1)
        
    try:
        chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
        full_extracted_str = ""
        for b in chars:
            if len(b) == 8:
                full_extracted_str += chr(int(b, 2))
        
        if "SHADOW_V5_" not in full_extracted_str or "_END_OF_SHADOW_" not in full_extracted_str:
            return "❌ ERROR METHOD: Gagal menemukan tanda data. Metode LSB, Password, atau Gambar salah!", False
            
        start_idx = full_extracted_str.find("SHADOW_V5_") + len("SHADOW_V5_")
        end_idx = full_extracted_str.find("_END_OF_SHADOW_")
        
        clean_ciphertext = full_extracted_str[start_idx:end_idx]
        return clean_ciphertext, True
    except Exception as e: 
        return f"❌ ERROR: Gagal menerjemahkan aliran bit biner. (Detail: {str(e)})", False

def plot_advanced_forensics(orig, stego, mode_name):
    plt.style.use('dark_background')
    diff = cv2.absdiff(orig, stego)
    mutation_map = (diff[:,:,0] * 255).astype(np.uint8)
    
    fig, axs = plt.subplots(2, 2, figsize=(12, 8))
    fig.patch.set_facecolor('none') 
    
    axs[0, 0].imshow(orig)
    axs[0, 0].set_title("1. Original Image Preview", color='#6366f1', weight='bold')
    axs[0, 0].axis('off')
    
    axs[0, 1].imshow(mutation_map, cmap='gray')
    axs[0, 1].set_title(f"2. Pixel Mutation Map ({mode_name})", color='#6366f1', weight='bold')
    axs[0, 1].axis('off')
    
    axs[1, 0].hist(orig.ravel(), bins=256, color='#3b82f6', alpha=0.6)
    axs[1, 0].set_title("3. Original Color Histogram", color='#94a3b8')
    axs[1, 0].set_facecolor('none')
    
    axs[1, 1].hist(stego.ravel(), bins=256, color='#a855f7', alpha=0.6)
    axs[1, 1].set_title("4. Stego Color Histogram", color='#94a3b8')
    axs[1, 1].set_facecolor('none')
    
    plt.tight_layout()
    return fig

# ==============================================================================
# 📱 APP CONTROLLER (Persistent Session State)
# ==============================================================================

if 'keys' not in st.session_state: st.session_state['keys'] = {"pub": "", "priv": ""}
if 'sender_msg' not in st.session_state: st.session_state['sender_msg'] = ""
if 'sender_pub' not in st.session_state: st.session_state['sender_pub'] = ""
if 'last_cipher' not in st.session_state: st.session_state['last_cipher'] = None
if 'stego_success' not in st.session_state: st.session_state['stego_success'] = False
if 'saved_img_matrix' not in st.session_state: st.session_state['saved_img_matrix'] = None
if 'saved_img_name' not in st.session_state: st.session_state['saved_img_name'] = ""

with st.sidebar:
    st.markdown('<h1 class="sidebar-title">🎭 Shadow-Script</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#a855f7; font-size:12px; font-weight:bold; margin-top:-10px;">Hybrid Classic & Modern Cryptosystem</p>', unsafe_allow_html=True)
    operator_name = st.text_input("Operator System:", value="Fauzil Muttaqin")
    st.divider()
    menu = st.radio("Sistem Navigasi Core:", [
        "1. Identity Setup (Admin/User)", 
        "2. Sender Module (Encrypt & Hide)", 
        "3. Receiver Module (Extract & Decrypt)",
        "4. File Cryptor Module (Document Shield)"
    ])
    st.divider()
    if st.button("🗑️ Reset Core Session"):
        st.session_state.clear()
        st.rerun()

# --- MODULE 1: SETUP KUNCI ---
if menu == "1. Identity Setup (Admin/User)":
    st.header("🔑 RSA Key Management Engine")
    st.info("Gunakan menu ini untuk membuat sepasang identitas kriptografi baru.kunci rapat-rapat Private Key Anda.")
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    if st.button("Generate RSA 2048-bit Identity Matrix"):
        new_key = RSA.generate(2048)
        st.session_state['keys']["priv"] = new_key.export_key().decode()
        st.session_state['keys']["pub"] = new_key.publickey().export_key().decode()
        st.success("Asymmetric Keypairs Successfully Generated!")
    
    if st.session_state['keys']["pub"]:
        st.write("---")
        c1, c2 = st.columns(2)
        
        with c1: 
            st.markdown("🌐 **Public Key (Klik kanan-atas untuk salin):**")
            st.code(st.session_state['keys']["pub"], language="markdown")
            st.download_button(
                label="📥 Download Public Key (.txt)",
                data=st.session_state['keys']["pub"],
                file_name="public_key.txt",
                mime="text/plain"
            )
            
        with c2: 
            st.markdown("🔏 **Private Key (RAHASIA - Jangan Dibagikan):**")
            st.code(st.session_state['keys']["priv"], language="markdown")
            st.download_button(
                label="📥 Download Private Key (.txt)",
                data=st.session_state['keys']["priv"],
                file_name="private_key.txt",
                mime="text/plain"
            )
    st.markdown('</div>', unsafe_allow_html=True)

# --- MODULE 2: SENDER (PENGIRIM) ---
elif menu == "2. Sender Module (Encrypt & Hide)":
    st.header("📤 Sender Module: Secure Hybrid Carrier Injection")
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    
    st.session_state.sender_msg = st.text_input("Input Teks Rahasia:", value=st.session_state.sender_msg, placeholder="Ketik pesan Anda di sini...")
    
    st.subheader("🛠️ Kriptosistem Layer 1: Caesar Cipher (Klasik)")
    caesar_shift = st.number_input("Tentukan Nilai Pergeseran (Key Shift):", min_value=1, max_value=255, value=10, step=1)
    
    st.subheader("🛠️ Kriptosistem Layer 2: Asymmetric RSA (Modern)")
    st.session_state.sender_pub = st.text_area("Input Public Key Penerima Target:", value=st.session_state.sender_pub, placeholder="Tempel Public Key disini...")
    
    if st.button("Jalankan Enkripsi Hybrid"):
        if not st.session_state.sender_msg or not st.session_state.sender_pub: 
            st.error("Gagal Operasi: Kolom isi pesan dan kunci tujuan tidak boleh kosong!")
        else:
            # Step 1: Jalankan Kripto Klasik Caesar Cipher + Ambil Logs Matematikanya
            classic_cipher, math_logs = caesar_cipher_engine_with_trace(st.session_state.sender_msg, caesar_shift, mode="encrypt")
            
            # Step 2: Jalankan Kripto Modern RSA dari hasil Caesar Cipher (Super Double Layer!)
            res, ok = rsa_encrypt(classic_cipher, st.session_state.sender_pub)
            
            if ok: 
                st.session_state.last_cipher = res
                st.success("🔒 Sukses Enkripsi Super! Pesan melalui proses Caesar Cipher -> RSA Core.")
                
                # --- CONTAINER TRANSPARANSI PROSES MATEMATIKA ---
                st.markdown("### 🧮 Transparansi Proses Kriptografi Klasik")
                with st.expander("👁️ Klik untuk Melihat Proses Matematika Per Karakter (Modulo 256)", expanded=True):
                    st.markdown("**Rumus Utama Enkripsi:** $E(x) = (x + k) \pmod{256}$")
                    for log in math_logs:
                        st.write(f"• {log}")
                
                # Menampilkan demonstrasi perbedaan kelemahan klasik vs modern untuk bahan presentasi
                col_demo1, col_demo2 = st.columns(2)
                with col_demo1:
                    st.warning("⚠️ Layer Klasik (Caesar Cipher Text):")
                    st.code(classic_cipher)
                with col_demo2:
                    st.info("💎 Layer Modern (Final RSA Encrypted Base64):")
                    st.code(res)
            else: 
                st.error(res)
                st.session_state.last_cipher = None
            
    if st.session_state.last_cipher:
        st.divider()
        st.subheader("🖼️ Steganography Injection Panel")
        
        file_up = st.file_uploader("Pilih Objek Foto PNG Asli (Carrier):", type=["png"])
        
        if file_up:
            pil_raw = Image.open(file_up).convert("RGB")
            st.session_state.saved_img_matrix = np.array(pil_raw, dtype=np.uint8)
            st.session_state.saved_img_name = file_up.name
        
        if st.session_state.saved_img_matrix is not None:
            raw_rgb = st.session_state.saved_img_matrix
            img_name = st.session_state.saved_img_name
            
            h, w, c = raw_rgb.shape
            total_capacity_bits = h * w * c
            
            header_len = len("SHADOW_V5_") + len("_END_OF_SHADOW_")
            required_bits = (header_len + len(st.session_state.last_cipher)) * 8
            
            col_img1, col_img2 = st.columns([1, 2])
            with col_img1:
                st.image(raw_rgb, caption=f"Active Carrier Image: {img_name}", use_container_width=True)
            with col_img2:
                st.markdown("### 📊 Real-time Payload Calculation")
                st.write(f"• Dimensi Gambar: `{w} x {h}` px (`{c}` Channels)")
                st.write(f"• Total Space Tersedia: `{total_capacity_bits}` bits")
                st.write(f"• Bit Terpakai Payload: `{required_bits}` bits")
                
                if required_bits > total_capacity_bits:
                    st.error(f"❌ DATA OVERFLOW: Resolusi gambar terlalu rendah.")
                    st.session_state.stego_success = False
                else:
                    st.success("✅ Kapasitas gambar memadai untuk menampung enkripsi payload.")
            
            c1, c2 = st.columns(2)
            with c1: stego_mode = st.selectbox("Algoritma Pemetaan LSB:", ["Sequential LSB", "Random LSB"])
            with c2: 
                if stego_mode == "Random LSB":
                    stego_pwd = st.text_input("Suntik Password Pengunci (Wajib):", type="password")
                else:
                    stego_pwd = ""
            
            btn_embed = st.button("Mulai Suntik Data Rahasia", disabled=(required_bits > total_capacity_bits))
            
            if btn_embed:
                stego, err = lsb_embed(raw_rgb, st.session_state.last_cipher, stego_mode, stego_pwd)
                if err: 
                    st.error(err)
                    st.session_state.stego_success = False
                else:
                    st.session_state.stego_success = True
                    st.session_state.stego_image = stego
                    st.session_state.active_mode = stego_mode
            
            if st.session_state.stego_success and (required_bits <= total_capacity_bits):
                st.success("Injeksi Bit ke Carrier Image Selesai!")
                st.pyplot(plot_advanced_forensics(raw_rgb, st.session_state.stego_image, st.session_state.active_mode))
                
                pil_image = Image.fromarray(st.session_state.stego_image.astype('uint8'))
                img_buffer = io.BytesIO()
                pil_image.save(img_buffer, format="PNG", compress_level=0) 
                stego_bytes = img_buffer.getvalue()
                
                st.download_button("💾 Download Stego Image (PNG)", stego_bytes, "stego_result.png", mime="image/png")
                
    st.markdown('</div>', unsafe_allow_html=True)

# --- MODULE 3: RECEIVER (PENERIMA) ---
elif menu == "3. Receiver Module (Extract & Decrypt)":
    st.header("📥 Receiver Module: Hybrid Signal Discovery & Extraction")
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    
    st.subheader("🔑 Input Kunci Otorisasi")
    my_priv = st.text_area("Masukkan Private Key Penerima untuk Otorisasi RSA (Modern):", value=st.session_state['keys']["priv"], placeholder="Tempel Private Key milik lu di sini...")
    recv_caesar_shift = st.number_input("Masukkan Kunci Pergeseran Caesar (Klasik):", min_value=1, max_value=255, value=10, step=1)
    
    st.divider()
    st.subheader("🖼️ Stego Image Data Retrieval")
    stego_up = st.file_uploader("Upload Stego Image Target (PNG):", type=["png"])
    
    if stego_up:
        pil_stego = Image.open(stego_up).convert("RGB")
        img_stego_rgb = np.array(pil_stego, dtype=np.uint8)
        
        c1, c2 = st.columns(2)
        with c1: ex_mode = st.selectbox("Metode Pembacaan LSB:", ["Sequential LSB", "Random LSB"])
        with c2: 
            if ex_mode == "Random LSB":
                ex_pwd = st.text_input("Password Dekode Akses:", type="password")
            else:
                ex_pwd = ""
        
        if st.button("Bongkar, Ekstrak & Dekripsi Pesan"):
            if not my_priv:
                st.error("❌ Gagal Operasi: Masukkan Private Key lu dulu di kolom atas, bro!")
            else:
                # Step 1: Ekstrak dari LSB Gambar
                extracted, ok_lsb = lsb_extract(img_stego_rgb, ex_mode, ex_pwd)
                if ok_lsb:
                    clean_ciphertext = extracted.strip()
                    st.success("🔒 Ciphertext Berhasil Diekstrak dari Gambar LSB!")
                    st.code(clean_ciphertext)
                    
                    # Step 2: Dekripsi Layer Modern (RSA)
                    rsa_decoded, ok_rsa = rsa_decrypt(clean_ciphertext, my_priv)
                    if ok_rsa:
                        st.warning("🔓 Layer Modern (RSA) Terbuka. Hasil Teks Masih Terkunci Caesar Cipher:")
                        st.code(rsa_decoded)
                        
                        # Step 3: Dekripsi Layer Klasik (Caesar) + Ambil Logs Matematika Baliknya
                        final_plaintext, math_logs_dec = caesar_cipher_engine_with_trace(rsa_decoded, recv_caesar_shift, mode="decrypt")
                        
                        # --- CONTAINER TRANSPARANSI PROSES MATEMATIKA DEKRIPSI ---
                        st.markdown("### 🧮 Transparansi Proses Dekripsi Klasik")
                        with st.expander("👁️ Klik untuk Melihat Proses Matematika Balik (Modulo 256)", expanded=True):
                            st.markdown("**Rumus Utama Dekripsi:** $D(c) = (c - k) \pmod{256}$")
                            for log in math_logs_dec:
                                w = st.write(f"• {log}")
                        
                        trigger_bat_effect() 
                        st.success(f"🔓 HYBRID DECIPHER SUKSES! ISI PESAN ASLI: {final_plaintext}")
                    else:
                        st.error(rsa_decoded)
                else:
                    st.error(extracted)
                    st.info("💡 Tips: Kalau ngirim antar laptop, mastiin kirim file gambar lewat 'Dokumen' di WA agar bit piksel tidak pecah.")
                    
    st.markdown('</div>', unsafe_allow_html=True)

# --- NEW MODULE 4: FILE CRYPTOR (DOKUMEN/.TXT/.PDF/.DOCX) ---
elif menu == "4. File Cryptor Module (Document Shield)":
    st.header("🛡️ File Cryptor Module: High-Performance Document Shield")
    st.info("Menu khusus untuk mengenkripsi berkas dokumen mentah (.pdf, .docx, .txt, dll) tanpa media gambar menggunakan standard industri Hybrid AES-GCM + RSA Matrix.")
    
    tab_enc, tab_dec = st.tabs(["🔒 Enkripsi File (Pengirim)", "🔓 Dekripsi File (Penerima)"])
    
    # --- A. SUB-TAB ENKRIPSI FILE ---
    with tab_enc:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.subheader("⚙️ Parameter Penguncian Berkas")
        
        target_pub_key = st.text_area("Masukkan Public Key RSA Tujuan:", value=st.session_state['keys']["pub"], placeholder="Tempel Public Key penerima di sini...", key="file_pub_input")
        raw_file_up = st.file_uploader("Upload Dokumen Asli yang Ingin Diamankan:", type=["pdf", "docx", "txt", "xlsx", "zip", "png", "jpg"])
        
        if st.button("Eksekusi Amankan Berkas 🚀"):
            if not target_pub_key or not raw_file_up:
                st.error("❌ Operasi Ditolak: Public Key dan File Dokumen wajib diisi!")
            else:
                # Ambil byte data file mentah
                file_bytes = raw_file_up.read()
                
                # Proses Enkripsi Hybrid AES + RSA
                encrypted_payload, ok = hybrid_encrypt_file(file_bytes, target_pub_key)
                
                if ok:
                    st.success(f"🔒 Berkas '{raw_file_up.name}' Sukses Dienkripsi Menjadi Paket Data Aman!")
                    st.info("💡 Penjelasan Sistem: File berhasil dikunci menggunakan algoritma Simetris AES-GCM 128-bit, lalu Kunci AES tersebut digembok erat menggunakan Public Key RSA-2048 milik target.")
                    
                    # Siapkan tombol download file rusak (.enc)
                    new_filename = raw_file_up.name + ".enc"
                    st.download_button(
                        label=f"📥 Download Encrypted File ({new_filename})",
                        data=encrypted_payload,
                        file_name=new_filename,
                        mime="application/octet-stream"
                    )
                else:
                    st.error(encrypted_payload)
        st.markdown('</div>', unsafe_allow_html=True)
        
    # --- B. SUB-TAB DEKRIPSI FILE ---
    with tab_dec:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.subheader("⚙️ Parameter Pembongkaran Berkas")
        
        my_priv_key = st.text_area("Masukkan Private Key RSA Anda untuk Otorisasi:", value=st.session_state['keys']["priv"], placeholder="Tempel Private Key Anda di sini...", key="file_priv_input")
        enc_file_up = st.file_uploader("Upload File Rusak Berformat (.enc):", type=["enc"])
        
        if st.button("Bongkar & Pulihkan Berkas 🔓"):
            if not my_priv_key or not enc_file_up:
                st.error("❌ Operasi Ditolak: Private Key dan Berkas .enc wajib dilampirkan!")
            else:
                # Ambil biner data enc
                payload_bytes = enc_file_up.read()
                
                # Proses Dekripsi Hybrid
                decrypted_bytes, ok = hybrid_decrypt_file(payload_bytes, my_priv_key)
                
                if ok:
                    trigger_bat_effect()
                    st.success("🔓 BERKAS SUKSES DIPULIHKAN 100% TANPA CACAT DATA!")
                    
                    # Kembalikan nama file asli (buang ekstensi .enc)
                    original_name = enc_file_up.name.replace(".enc", "")
                    
                    st.download_button(
                        label=f"📥 Download Original File ({original_name})",
                        data=decrypted_bytes,
                        file_name=original_name,
                        mime="application/octet-stream"
                    )
                else:
                    st.error(decrypted_bytes)
        st.markdown('</div>', unsafe_allow_html=True)