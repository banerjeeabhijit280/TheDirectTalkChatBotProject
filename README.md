# LinkedIn Post Generator 

A Python-based AI command-line tool that generates high-quality, practical, and non-cringey LinkedIn posts using Google's Gemini API (`gemini-2.5-flash`). This project is designed as a perfect beginner-friendly Generative AI application, focusing on realistic prompt engineering and conversational AI memory.

##  Features

- **Professional Persona:** The AI is instructed to act as a practical software engineer, avoiding corporate jargon, buzzwords, and "fake motivation".
- **Two Unique Modes:**
  - **Normal Mode:** Generates grounded, insightful posts with short paragraphs, hooks, and actionable takeaways.
  - **Sarcastic Mode:** A reality-check driven tone that adds a touch of developer humor and slight sarcasm to the generated posts.
- **Conversational Memory:** Uses a continuous chat session, meaning the AI remembers the context of your conversation as you chat with it.
- **Secure Configuration:** Uses environment variables (`.env`) to securely manage API keys.

---

##  Prerequisites

Before you begin, ensure you have the following installed:
1. **Python 3.8+**
2. **A Google Gemini API Key:** You can get one from Google AI Studio.

---

##  Setup and Installation

1. **Clone the repository (or navigate to your project folder):**
   ```bash
   cd TheDirectTalkChatBotProject
   ```

2. **Install the required dependencies:**
   The project requires the official Google GenAI SDK and `python-dotenv` for environment variable management.
   ```bash
   pip install google-genai python-dotenv
   ```

3. **Configure your API Key:**
   Create a new file named `.env` in the root of your project directory and add your Gemini API key:
   ```env
   GENAI_API_KEY=your_api_key_here
   ```

---

##  Usage

Run the script from your terminal:

```bash
python LinkedinPostGenerator.py
```

### Available Commands inside the CLI:

Once the script is running, you can interact with the AI using the following commands:

* **Generate a Post:** Type `post: <your topic>` to explicitly ask the AI to draft a LinkedIn post.
  * *Example:* `post: How I learned Java Spring Boot in a weekend`
* **Switch to Sarcastic Mode:** Type `mode sarcastic` to toggle the sarcastic, reality-check tone.
* **Chat Normally:** You can just type regular conversational text. Since it's a chat session, you can ask it to refine previous outputs (e.g., "Make that shorter", "Add more bullet points").
* **Exit:** Type `exit` to stop the script.

---

##  How it Works (Under the Hood)

Here is a breakdown of the core GenAI concepts used in this code:

1. **Client Initialization & Security (`dotenv`)**
   The script starts by loading your `.env` file using the `load_dotenv()` function. It retrieves the `GENAI_API_KEY` and initializes the `genai.Client`. This ensures your secret keys are never hardcoded into the script itself.

2. **System Instructions (Prompt Engineering)**
   When creating the chat session (`client.chats.create`), the script uses a **System Instruction**. This is a powerful GenAI feature that sets the underlying behavior of the model before the user even says anything. 
   Our system prompt forces the AI to:
   - Hook the reader in the first line.
   - Use short paragraphs and occasional bullet points.
   - Avoid overhype, corporate jargon, and fake storytelling.

3. **Stateful Chat Sessions (`client.chats.create`)**
   Instead of just sending a single prompt and getting a single answer, the script creates a `chat` object. This maintains conversational history. Every time you call `chat.send_message(prompt)`, the API remembers what was said previously, allowing for dynamic follow-ups.

4. **Dynamic Prompt Injection (Sarcastic Mode)**
   When you switch to `mode = "sarcastic"`, the script doesn't completely change the system instructions. Instead, it dynamically modifies your input prompt before sending it to the AI by appending: `\nTone: Slightly sarcastic and reality-check driven.` This seamlessly alters the AI's output tone on the fly.
