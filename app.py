import streamlit as st
import os
import PyPDF2

from dotenv import load_dotenv
from summarizer import summarize_paper

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Research Paper Summarizer & Gap Finder",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Research Paper Summarizer & Gap Finder")

st.write(
    "Upload a research paper, paste content, or enter a research topic for analysis."
)

# -------------------------
# Upload File
# -------------------------

uploaded_file = st.file_uploader(
    "Upload Research Paper",
    type=["pdf", "txt"]
)

paper_text = ""

if uploaded_file is not None:

    try:

        if uploaded_file.type == "application/pdf":

            pdf_reader = PyPDF2.PdfReader(
                uploaded_file
            )

            for page in pdf_reader.pages:

                text = page.extract_text()

                if text:
                    paper_text += text + "\n"

        else:

            paper_text = uploaded_file.read().decode(
                "utf-8"
            )

        st.success("File loaded successfully.")

    except Exception as e:

        st.error(
            f"Error reading file: {str(e)}"
        )

# -------------------------
# Paste Paper Content
# -------------------------

paper_text_manual = st.text_area(
    "Or Paste Research Paper Content",
    height=250
)

# -------------------------
# Enter Research Topic
# -------------------------

research_topic = st.text_input(
    "Or Enter Research Topic"
)

# -------------------------
# Determine Input Source
# -------------------------

if paper_text_manual.strip():

    paper_text = paper_text_manual

elif research_topic.strip():

    paper_text = f"""
Research Topic:
{research_topic}

Provide:
1. Research Overview
2. Current Trends
3. Key Findings
4. Research Gaps
5. Future Scope
6. Potential Project Ideas
"""

# -------------------------
# Analyze Button
# -------------------------

if st.button("Analyze Research"):

    if paper_text.strip() == "":

        st.warning(
            "Please upload a paper, paste content, or enter a topic."
        )

    elif not API_KEY:

        st.error(
            "Gemini API Key not found."
        )

    else:

        try:

            with st.spinner(
                "Analyzing Research..."
            ):

                result = summarize_paper(
                    paper_text,
                    API_KEY
                )

            st.success(
                "Analysis Completed!"
            )

            st.markdown(result)

            st.download_button(
                label="📥 Download Report",
                data=result,
                file_name="Research_Analysis.md",
                mime="text/markdown"
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

st.markdown("---")

st.caption(
    "Research Paper Summarizer & Gap Finder | Powered by Gemini API"
)