import requests
import sounddevice as sd
import pyttsx3
import queue
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = "./models/vosk-model-small"  # local path

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

print("🎙️ Listening... Speak something (Ctrl+C to exit)")
model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, 16000)

tts = pyttsx3.init()
voices = tts.getProperty('voices')
for v in voices:

    for i, v in enumerate(voices):
        print(i, v.name, v.id)
        
    if "female" in v.name.lower():
        tts.setProperty('voice', v.id)
        break
tts.setProperty('rate', 150)

try:
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                text = json.loads(rec.Result()).get("text", "")
                if text:
                    print("You:", text)
                    res = requests.post("http://localhost:8000/talk", json={"text": text})
                    reply = res.json()["reply"]
                    print("Sia:", reply)
                    tts.say(reply)
                    tts.runAndWait()
except KeyboardInterrupt:
    print("🛑 Exiting...")
