import streamlit as st
from google import genai

# Page configuration

st.set_page_config(
page_title="AI Notes Summariser",
page_icon="📝",
layout="centered"
)

# Custom CSS

st.markdown("""

\<style> .stApp {     background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 50%, #fbc2eb 100%); }  .block-container {     max-width: 850px;     padding-top: 2rem;     padding-bottom: 3rem; }  .hero {     background: linear-gradient(120deg, #5b21b6, #2563eb, #0891b2);     padding: 35px 25px;     border-radius: 22px;     text-align: center;     color: white;     box-shadow: 0 10px 30px rgba(40, 30, 120, 0.25);     margin-bottom: 25px; }  .hero h1 {     color: white !important;     font-size: 38px;     font-weight: 800;     margin-bottom: 10px; }  .hero p {     color: #eaf6ff !important;     font-size: 17px; }  .section-card {     background: rgba(255,255,255,0.94);     padding: 25px;     border-radius: 20px;     box-shadow: 0 8px 25px rgba(50,50,100,0.12);     margin-bottom: 20px; }  .stTextArea textarea {     background-color: #ffffff !important;     color: #202044 !important;     border: 2px solid #8b5cf6 !important;     border-radius: 14px !important;     font-size: 16px !important; }  .stTextArea label {     color: #312e81 !important;     font-weight: 700 !important; }  .stButton button {     width: 100%;     background: linear-gradient(90deg, #7c3aed, #2563eb, #0891b2);     color: white !important;     border: none;     border-radius: 14px;     padding: 14px;     font-size: 18px;     font-weight: 700;     transition: 0.3s; }  .stButton button\:hover {     background: linear-gradient(90deg, #5b21b6, #1d4ed8, #0e7490);     transform: translateY(-2px);     box-shadow: 0 6px 18px rgba(60,40,160,0.3); }  .summary-card {     background: linear-gradient(135deg, #ffffff, #eff6ff);     border-left: 6px solid #7c3aed;     padding: 25px;     border-radius: 16px;     color: #202044;     box-shadow: 0 8px 25px rgba(50,50,100,0.12); }  .footer {     text-align: center;     color: #3730a3;     font-size: 13px;     margin-top: 30px;     font-weight: 600; }  \</style>

""", unsafe_allow_html=True)

# Header

st.markdown("""

\<div class="hero">     \<h1>📝 AI Notes Summariser\</h1>     \<p>Transform lengthy study notes into simple and clear summaries!\</p>     \<p>✨ Smart Learning | ⚡ Fast Results | 🎓 Easy Understanding\</p> \</div> """, unsafe_allow_html=True)

# Input section

st.markdown('\<div class="section-card">', unsafe_allow_html=True)

st.markdown("### 📚 Enter Your Study Notes")

notes = st.text_area(
"Paste your notes below:",
height=250,
placeholder="Paste your study notes here..."
)

st.markdown('\</div>', unsafe_allow_html=True)

# Summarise button

if st.button("✨ Generate My Summary"):

```
if not notes.strip():
    st.warning("⚠️ Please paste your notes first.")

else:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
        client = genai.Client(api_key=api_key)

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
            st.markdown("""
            <div class="summary-card">
                <h2>🎯 Your AI Generated Summary</h2>
            </div>
            """, unsafe_allow_html=True)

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
```

# Footer

st.markdown("""

\<div class="footer">
&#x20;   💜 AI Notes Summariser | Powered by Google Gemini
&#x20;   \<br>\<br>
&#x20;   Learn Smarter • Save Time • Study Better
\</div>
""", unsafe_allow_html=True)

