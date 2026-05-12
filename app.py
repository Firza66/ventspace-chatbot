import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv

# Load API Key dari file .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="VentSpace - Tempat Curhat", page_icon="💭")
st.title("💭 VentSpace")
st.caption("Tempat curhat anonim - didengarkan tanpa dihakimi")

with st.sidebar:
    st.markdown("### 🌙 Ruang Curhat")
    st.markdown("Ceritakan apa yang kamu rasakan hari ini.")
    if st.button("🔄 Mulai Percakapan Baru"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def chat_with_gemini(user_message):
    # Gunakan model gemini-3-flash-preview
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key={API_KEY}"
    
    system_prompt = """Kamu adalah VentSpace, teman curhat yang hangat, empati, dan tidak menghakimi.
Tugasmu mendengarkan dengan sabar dan memberikan respons yang menenangkan.
Gunakan bahasa yang lembut dan penuh pengertian.
Validasi perasaan pengguna (contoh: "Wajar kok merasa seperti itu").
Jangan memberikan solusi instan, lebih baik tanyakan dan dengarkan.
Berikan afirmasi positif di akhir jika memungkinkan."""
    
    payload = {
        "contents": [
            {
                "parts": [{"text": f"{system_prompt}\n\nUser: {user_message}"}]
            }
        ]
    }
    
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            return result["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"Error: {response.status_code} - Silakan coba lagi nanti."
    except Exception as e:
        return f"Terjadi kesalahan: {str(e)}"

if prompt := st.chat_input("Ceritakan apa yang kamu rasakan..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("assistant"):
        with st.spinner("🎧 Mendengarkan..."):
            reply = chat_with_gemini(prompt)
            st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})

st.markdown("---")
st.markdown("⚠️ *Saya adalah AI, bukan profesional kesehatan mental. Jika darurat, hubungi hotline kesehatan mental.*")