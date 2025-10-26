# phase1_sia.py
import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import pyttsx3
import os
import sys

# Path to vosk model folder (update if needed)
MODEL_PATH = "/models/vosk-model-small"  # <-- put your model here

if not os.path.exists(MODEL_PATH):
    print(f"Model not found at {MODEL_PATH}. Please download a Vosk Hindi model and set MODEL_PATH.")
    sys.exit(1)

sample_rate = 16000
device = None  # None = default device

q = queue.Queue()

def audio_callback(indata, frames, time, status):
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

# Initialize model & recognizer
model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, sample_rate)

# Initialize TTS
tts_engine = pyttsx3.init()
# pick female voice if available
voices = tts_engine.getProperty('voices')

if not voices:
    print("⚠️ No voices found! Make sure Windows TTS voices are installed.")
else:
    for i, v in enumerate(voices):
        print(f"{i}: Name: {v.name}, ID: {v.id}, Languages: {v.languages}")


# try to select a female voice
for v in voices:

    for i, v in enumerate(voices):
        print(i, v.name, v.id)

    # if "female" in v.name.lower() or "zira" in v.name.lower() or "samantha" in v.name.lower():
    if "female" in v.name.lower():
        tts_engine.setProperty('voice', v.id)
        break

# optional: set rate and volume
tts_engine.setProperty('rate', 150)
tts_engine.setProperty('volume', 0.9)

def simple_response(transcript: str) -> str:
    """Very small rule-based responder in Hindi. We'll expand later to an LLM."""
    t = transcript.strip().lower()
    if not t:
        return "Kya aap bol rahe hain? Maine kuch nahi suna."
    if "namaste" in t or "hello" in t or "hi" in t:
        return "Namaste Vaibhav! Main Sia hoon. Aap kaise ho?"
    if "kaise ho" in t or "kaisi ho" in t:
        return "Main theek hoon, dhanyavaad! Aap bataiye, main aapki kaise madad kar sakti hoon?"
    if "chrome kholo" in t or "browser kholo" in t:
        return "Thik hai, main Chrome kholoongi."  # action will be added in Phase 2
    if "ruk jao" in t or "stop" in t:
        return "Theek hai, main ruk rahi hoon."
    # default fallback
    return "Maaf kijiye, mujhe samajh nahi aaya. Kya aap dobara bol sakte hain?"

def speak(text: str):
    tts_engine.say(text)
    tts_engine.runAndWait()

def main():
    print("Sia Phase 1: Listening... (Press Ctrl+C to stop)")
    try:
        with sd.RawInputStream(samplerate=sample_rate, blocksize = 8000, dtype='int16',
                               channels=1, callback=audio_callback):
            while True:
                data = q.get()
                if rec.AcceptWaveform(data):
                    res = rec.Result()
                    j = json.loads(res)
                    text = j.get("text", "")
                    if text:
                        print("You said:", text)
                        response = simple_response(text)
                        print("Sia:", response)
                        speak(response)
                else:
                    # partial can be read if needed:
                    # partial = rec.PartialResult()
                    pass
    except KeyboardInterrupt:
        print("\nStopping...")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
