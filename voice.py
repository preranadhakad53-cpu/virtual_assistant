import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env.local file
load_dotenv()

# 🧠 Configure the Gemini API key
# Make sure you have your Gemini API key set as an environment variable
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in your .env.local file.")

genai.configure(api_key=gemini_api_key)


# 🎙 Text-to-Speech setup
def speak(text):
    """Convert text to speech."""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# 🎧 Speech-to-Text setup
def listen():
    """Listen to user's voice and return recognized text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        print("⚠ Speech recognition service unavailable.")
        return ""

# 💬 Gemini conversational AI
def ai_response(user_prompt):
    """Send the user's prompt to Gemini model and return AI response."""
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(user_prompt)
        return response.text.strip()
    except Exception as e:
        print("⚠ AI Error:", e)
        return "Sorry, there was an issue communicating with the AI."

# 🚀 Main assistant loop
def main():
    speak("Hello! I'm your Gemini voice assistant. How can I help you today?")
    while True:
        query = listen().lower()
        if "exit" in query or "stop" in query or "quit" in query:
            speak("Goodbye! Have a great day.")
            break
        elif query:
            reply = ai_response(query)
            print("🤖 Assistant:", reply)
            speak(reply)

if __name__ == "__main__":
    main()