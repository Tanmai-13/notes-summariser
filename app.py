import streamlit as st
from google import genai

st.set_page_config(page_title="AI Notes Summariser", page_icon="📝")

st.title("📝 AI Notes Summariser")
st.write("Paste your study notes and get a simple summary in five bullet points.")

notes = st.text_area("Paste your notes here", height=250)

if st.button("Summarise"):
    if not notes.strip():
        st.warning("Please paste some notes first.")
    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
            client = genai.Client(api_key=api_key)

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=(
                    "Summarise the following study notes in exactly five simple "
                    "bullet points. Use only the supplied text. Do not invent details.\n\n"
                    + notes
                ),
            )

            st.subheader("Summary")
            st.markdown(response.text or "No summary was returned.")
            st.caption("AI-generated summary. Please verify important information.")

        except Exception as e:
            st.error(f"Error: {type(e).__name__}")
            st.code(str(e))
