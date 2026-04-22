import speech_recognition as sr
import sounddevice as sd
import numpy as np

def listen():
    recognizer = sr.Recognizer()

    try:
        print("🎤 Listening...")

        duration = 5  # seconds
        samplerate = 16000

        audio = sd.rec(int(duration * samplerate),
                       samplerate=samplerate,
                       channels=1,
                       dtype='int16')
        sd.wait()

        audio_data = sr.AudioData(audio.tobytes(), samplerate, 2)

        text = recognizer.recognize_google(audio_data)
        return text

    except Exception:
        return ""