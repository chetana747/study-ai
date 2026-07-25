import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_story(text):

    prompt = f"""
    You are a teacher for children aged 6-10.

    Explain the following text as a fun story.

    Use simple English.

    Keep it engaging.

    End with one fun question.

    Text:
    {text}
    """

    response = model.generate_content(prompt)

    return response.text