import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up the UI layout
st.set_page_config(page_title="LinkedIn Post Generator", page_icon="🚀")
st.title("LinkedIn Post Generator 🚀")
st.write("Generate high-quality, non-cringey LinkedIn posts with AI!")

# --- Sidebar settings ---
with st.sidebar:
    st.header("Settings")
    sarcastic_mode = st.toggle("Sarcastic Mode 😈")
    st.write("Enable a slightly sarcastic, reality-check driven tone.")
    
    if st.button("Clear Chat History"):
        # Reset the chat memory on click
        st.session_state.messages = []
        if "chat_session" in st.session_state:
            del st.session_state["chat_session"]
        st.rerun()

# --- Initialize GenAI Client ---
@st.cache_resource
def get_genai_client():
    api_key = os.getenv("GENAI_API_KEY") 
    if not api_key:
        st.error("⚠️ API key not found. Please check your **.env** file.")
        st.stop()
    return genai.Client(api_key=api_key)

try:
    client = get_genai_client()
except Exception as e:
    st.error(f"Failed to initialize client: {e}")
    st.stop()

# --- Initialize Chat Session in Streamlit State ---
# This ensures the model remembers the conversation as you keep typing
if "chat_session" not in st.session_state:
    st.session_state.chat_session = client.chats.create(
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

# Array to keep track of the messages to display in the UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Render existing chat history ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Chat Input Box ---
prompt = st.chat_input("Topic (e.g., 'How I learned Spring Boot' or 'post: debugging errors')...")

if prompt:
    # 1. Display user's prompt in the chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Modify prompt identical to the CLI script logic
    api_prompt = prompt
    if prompt.lower().startswith("post:"):
        topic = prompt[5:].strip()
        api_prompt = f"Write a LinkedIn post about: {topic}"

    if sarcastic_mode:
        api_prompt += "\n\nTone Instruction: Make this slightly sarcastic and reality-check driven."

    # 3. Call the Gemini API and show response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        try:
            with st.spinner("Generating your post..."):
                response = st.session_state.chat_session.send_message(api_prompt)
                message_placeholder.markdown(response.text)
            
            # Save the AI's response to display history
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            
        except Exception as e:
            st.error(f"Error from Gemini API: {e}")
