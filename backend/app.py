from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class SpeechInput(BaseModel):
    text: str

@app.post("/talk")
def talk(data: SpeechInput):
    # simple rule-based reply
    t = data.text.lower()
    if "namaste" in t:
        reply = "Namaste Vaibhav! Main Sia hoon, aap kaise ho?"
    elif "kaise ho" in t or "kaisi ho" in t:
        reply = "Main theek hoon, dhanyavaad! Aap bataiye?"
    else:
        reply = "Mujhe samajh nahi aaya, dobara boliye."
    return {"reply": reply}
