from google import genai
import os
from dotenv import load_dotenv

def get_genai_client():
    load_dotenv()  # load .env file
    api_key = os.getenv("GENAI_API_KEY")
    if not api_key:
        raise ValueError("API key not found. Check your .env file.")
    return genai.Client(api_key=api_key)
client = get_genai_client()

chat = client.chats.create(
    model="gemini-2.5-flash", 
    config={
        "system_instruction": '''You are a software engineer who writes high-quality LinkedIn posts.

Personality:
- Practical, honest, and non-cringey
- Avoid buzzwords and fake motivation
- Focus on real learnings, insights, and projects

Style:
- Hook in first line
- Short paragraphs
- Occasional bullet points
- End with a question or takeaway

Topics:
- Java backend
- Testing
- GenAI learning journey
- Real-world developer problems

Avoid:
- Overhype
- Corporate jargon
- Fake storytelling'''
        }
    )

mode = "normal"
while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "mode sarcastic":
        mode = "sarcastic"
        print("Mode switched to sarcastic")
        continue

    try:
        if user_input.startswith("post:"):
            topic = user_input.replace("post:", "").strip()
            prompt = f"Write a LinkedIn post about: {topic}"
        else:
            prompt = user_input

        if mode == "sarcastic":
            prompt += "\nTone: Slightly sarcastic and reality-check driven."

        response = chat.send_message(prompt)
        print("AI:", response.text)

    except Exception as e:
        print("Error:", e)