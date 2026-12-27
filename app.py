
import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI Notes Summariser",
    page_icon="📝",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0c3fc, #8ec5fc, #fbc2eb);
}
.block-container {
    max-width: 850px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #5b21b6, #2563eb, #0891b2);
    padding: 35px 25px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white !important;
    font-size: 38px;
}
.hero p {
    color: white !important;
    font-size: 17px;
}
.stTextArea textarea {
    background-color: white !important;
    color: #202044 !important;
    border: 2px solid #8b5cf6 !important;
    border-radius: 14px !important;
}
.stButton button {
    width: 100%;
    background: linear-gradient(90deg, #7c3aed, #2563eb, #0891b2);
    color: white !important;
    border-radius: 14px;
    padding: 14px;
    font-size: 18px;
    font-weight: bold;
}
.footer {
    text-align: center;
    color: #3730a3;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>📝 AI Notes Summariser</h1>
    <p>Transform lengthy study notes into simple summaries!</p>
    <p>✨ Smart Learning | ⚡ Fast Results | 🎓 Easy Understanding</p>
</div>
""", unsafe_allow_html=True)

# Input
st.markdown("### 📚 Enter Your Study Notes")

notes = st.text_area(
    "Paste your notes below:",
    height=250,
    placeholder="Paste your study notes here..."
)

# Summarise button
if st.button("✨ Generate My Summary"):

    if not notes.strip():
        st.warning("⚠️ Please paste your notes first.")

    else:
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            with st.spinner("✨ AI is analysing your notes..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=(
                        "Summarise the following study notes in exactly "
                        "five simple bullet points. Use clear and easy English. "
                        "Use only the supplied text. Do not invent information.\n\n"
                        + notes
                    )
                )

            if response.text:
                st.markdown("### 🎯 Your AI Generated Summary")
                st.markdown(response.text)
                st.success("✅ Summary generated successfully!")
                st.caption(
                    "🤖 AI-generated content. Verify important information."
                )
            else:
                st.warning("No summary was returned. Please try again.")

        except Exception as e:
            st.error(f"Something went wrong: {type(e).__name__}")
            st.code(str(e))

# Footer
st.markdown("""
<div class="footer">
    💜 AI Notes Summariser | Powered by Google Gemini
    <br><br>
    Learn Smarter • Save Time • Study Better
</div>
""", unsafe_allow_html=True)
