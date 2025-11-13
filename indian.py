import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import os
import webbrowser
import subprocess
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 🧠 Configure Gemini API key
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")
genai.configure(api_key=gemini_api_key)


# 🎙 Text-to-Speech setup
def setup_tts_engine():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    selected_voice = None

    for voice in voices:
        if "zira" in voice.name.lower():
            selected_voice = voice
            break

    if not selected_voice:
        for voice in voices:
            if "heera" in voice.name.lower() or "ravi" in voice.name.lower():
                selected_voice = voice
                break

    if selected_voice:
        engine.setProperty('voice', selected_voice.id)
        print(f"✅ Using voice: {selected_voice.name}")
    else:
        print("⚠ Preferred voice not found. Using default voice.")

    engine.setProperty('rate', 180)
    engine.setProperty('volume', 1.0)
    return engine


engine = setup_tts_engine()

def speak(text):
    engine.say(text)
    engine.runAndWait()


# 🎧 Speech-to-Text
def listen():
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


# ⚙ Perform system-level actions
def handle_system_command(command):
    """Detect and execute system commands like opening apps or websites."""
    command = command.lower()

    if "open chrome" in command:
        speak("Opening Google Chrome.")
        try:
            subprocess.Popen("chrome")
        except FileNotFoundError:
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
            ]
            for path in chrome_paths:
                if os.path.exists(path):
                    subprocess.Popen(path)
                    return True
            speak("Sorry, I couldn't find Chrome installed on your system.")
        return True

    elif "open youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
        return True

    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")
        return True

    elif "open gmail" in command:
        speak("Opening Gmail.")
        webbrowser.open("https://mail.google.com")
        return True
    
    elif "open spotify" in command:
        speak("Opening Spotify.")
        webbrowser.open("https://open.spotify.com/")
        return True

    elif "open whatsapp" in command:
        speak("Opening WhatsApp Web.")
        webbrowser.open("https://web.whatsapp.com")
        return True

    elif "open jecrc erp" in command:
        speak("Opening JECRC ERP.")
        webbrowser.open("https://jecrc.mastersofterp.in/iitmsv4eGq0RuNHb0G5WbhLmTKLmTO7YBcJ4RHuXxCNPvuIw=?enc=EGbCGWnlHNJ/WdgJnKH8DA==")
        return True

    return False


# 💬 Gemini conversational AI
def ai_response(user_prompt):
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(user_prompt)
        return response.text.strip()
    except Exception as e:
        print("⚠ AI Error:", e)
        return "Sorry, there was an issue communicating with the AI."


# 🚀 Main assistant loop
def main():
    speak(" hello! i am your ai powered voice assistant, what's your problem")
    while True:
        query = listen().lower()
        if not query:
            continue

        if "exit" in query or "stop" in query or "quit" in query:
            speak("Goodbye! Have a great day.")
            break

        # Check if it's a system command
        if handle_system_command(query):
            continue

        # Otherwise, use Gemini
        reply = ai_response(query)
        print("🤖 Assistant:", reply)
        speak(reply)


if __name__ == "__main__":
    main()