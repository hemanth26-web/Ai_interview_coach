import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_question(domain, level):

    prompt = f"""
    Generate one interview question.

    Domain: {domain}
    Level: {level}

    Ask only one question.
    """

    response = model.generate_content(prompt)

    return response.text