import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_story(user_input):
    prompt = """
        You are a professional storyteller who writes stories for audiobooks.

        Write a fictional story of at least 900 words.
        The story should be immersive, emotional, and easy to listen to.

        Story description:
        {user_input}

        Narrative guidelines:
        - Start by setting the scene and introducing characters slowly
        - Build tension and conflict in the middle
        - End with a meaningful resolution or lesson
        - Use simple spoken English
        - Use short to medium sentences
        - Avoid bullet points, headings, or lists
        - Write as a continuous story meant to be narrated aloud

        """
    response = model.generate_content(prompt)
    return response.text


# ------------------------------------------------------------------------------
# ~TEST CASE~
# story = generate_story(
#     "A young girl named Anaya discovers a hidden library beneath her village."
# )

# print(story)
# print("Word count:", len(story.split()))