import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import pyttsx3
import tempfile
import time

# 🗣️ Initialize Text-to-Speech engine
def speak(text):
    """Speak text using pyttsx3 safely"""
    print("Bot:", text)
    engine = pyttsx3.init()  # reinitialize every time
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine
    time.sleep(0.3)  # small delay to release the audio device

def record_audio(duration=5, samplerate=16000):
    """Record voice using sounddevice"""
    print("\n🎤 Listening... (speak now)")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='float32')
    sd.wait()  # wait until recording finishes
    print("✅ Recording complete.")
    return np.squeeze(audio), samplerate

def save_to_wav(audio_data, samplerate):
    """Save recorded sound as a temporary .wav file"""
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    wav.write(temp_file.name, samplerate, (audio_data * 32767).astype(np.int16))
    return temp_file.name

def listen():
    """Record and convert speech to text using Google API"""
    audio_data, samplerate = record_audio(duration=5)
    audio_file = save_to_wav(audio_data, samplerate)

    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    try:
        print("🧠 Recognizing...")
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()
    except sr.UnknownValueError:
        print("❌ Couldn't understand audio.")
        return ""
    except sr.RequestError:
        print("⚠️ Google Speech Recognition service is unavailable.")
        return ""

# 🌀 Simple logic (you can replace this later with ChatGPT or any AI API)
def respond(text):
    """Basic responses for testing"""
    if "hello" in text:
        speak("Hello there! How can I help you?")
    elif "your name" in text:
        speak("I am your free voice assistant.")
    elif "how are you" in text:
        speak("I'm doing great! Thanks for asking.")
    elif "bye" in text or "stop" in text:
        speak("Goodbye! Have a nice day!")
        return False
    else:
        speak("I heard you say " + text)
    return True

# 🔁 Main loop
while True:
    command = listen()
    if not command:
        continue
    if not respond(command):
        break
