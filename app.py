import streamlit as st
import asyncio
import edge_tts
import tempfile
import os

st.set_page_config(page_title="AI Text to Sound (ភាសាខ្មែរ)", page_icon="🎙️", layout="centered")

# Custom CSS for Khmer Unicode Font Support & Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Kantumruy+Pro:wght@400;600;700&display=swap');
    
    html, body, [class*="css"], textarea, input, select, button {
        font-family: 'Kantumruy Pro', 'Khmer OS Battambang', 'Leelawadee UI', sans-serif !important;
    }
    .stTextArea textarea {
        font-size: 16px !important;
        line-height: 1.6 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("🎙️ AI Text to Sound Generator")
st.write("កម្មវិធីបំប្លែងអត្ថបទទៅជាសំឡេងដោយប្រើបច្ចេកវិទ្យា AI (គាំទ្រភាសាខ្មែរ 100% និងភាសាអង់គ្លេស)")

# Available Voices
VOICE_OPTIONS = {
    "🇰🇭 Khmer (Cambodia) - Sreymom (ស្រី)": "km-KH-SreymomNeural",
    "🇰🇭 Khmer (Cambodia) - Piseth (ប្រុស)": "km-KH-PisethNeural",
    "🇺🇸 English (US) - Jenny (Female)": "en-US-JennyNeural",
    "🇺🇸 English (US) - Guy (Male)": "en-US-GuyNeural",
    "🇺🇸 English (US) - Aria (Female)": "en-US-AriaNeural",
    "🇬🇧 English (UK) - Sonia (Female)": "en-GB-SoniaNeural",
    "🇬🇧 English (UK) - Ryan (Male)": "en-GB-RyanNeural",
}

# Input Text
default_khmer = "សួស្តី! នេះគឺជាកម្មវិធីបំប្លែងអត្ថបទទៅជាសំឡេង AI ដែលគាំទ្រភាសាខ្មែរយ៉ាងពេញលេញ។"
text_input = st.text_area(
    "បញ្ចូលអត្ថបទ (Enter Text):",
    value=default_khmer,
    height=140
)

col1, col2 = st.columns(2)
with col1:
    selected_voice_name = st.selectbox("ជ្រើសរើសសំឡេង AI (Choose Voice):", list(VOICE_OPTIONS.keys()))
    voice_id = VOICE_OPTIONS[selected_voice_name]

with col2:
    speed = st.slider("ល្បឿននៃការនិយាយ (Speech Speed):", min_value=-50, max_value=50, value=0, step=5, format="%d%%")
    speed_str = f"{speed:+d}%"

async def generate_speech(text, voice, rate):
    temp_mp3 = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_path = temp_mp3.name
    temp_mp3.close()
    
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    await communicate.save(temp_path)
    return temp_path

if st.button("🔊 បំប្លែង និងបង្កើតសំឡេង (Generate Sound)", type="primary", use_container_width=True):
    if not text_input.strip():
        st.warning("សូមបញ្ចូលអត្ថបទជាមុនសិន! (Please enter text first)")
    else:
        with st.spinner("⏳ កំពុងដំណើរការបង្កើតសំឡេង AI..."):
            try:
                audio_file_path = asyncio.run(generate_speech(text_input, voice_id, speed_str))
                
                with open(audio_file_path, "rb") as f:
                    audio_bytes = f.read()

                st.success("✅ បានបង្កើតសំឡេងដោយជោគជ័យ!")
                st.audio(audio_bytes, format="audio/mp3")

                st.download_button(
                    label="⬇️ ទាញយកឯកសារ MP3 (Download)",
                    data=audio_bytes,
                    file_name="ai_khmer_speech.mp3",
                    mime="audio/mp3"
                )

                # Clean up temp file
                try:
                    os.remove(audio_file_path)
                except Exception:
                    pass

            except Exception as e:
                st.error(f"Error: {e}")
