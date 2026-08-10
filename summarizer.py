import google.generativeai as genai
from prompt import SYSTEM_PROMPT

def summarize_paper(paper_text, api_key):

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    prompt = SYSTEM_PROMPT.format(
        paper_text=paper_text
    )

    response = model.generate_content(
        prompt
    )

    return response.text