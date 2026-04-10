import requests
import json
import speech_recognition as sr
import pyttsx3

def preguntar(mensaje):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3:8b",
                "prompt": mensaje,
                "stream": False
            }
        )
        return response.json()["response"]
    except:
        return "Error con Ollama"

def guardar_memoria(mensaje):
    try:
        with open("memoria.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(mensaje)

    with open("memoria.json", "w") as f:
        json.dump(data, f)

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Escuchando...")
        audio = r.listen(source)

    try:
        texto = r.recognize_google(audio, language="es-ES")
        return texto
    except:
        return "No entendí"

def hablar(texto):
    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()