import speech_recognition as sr
import pyaudio
from Chatbot import chatbot
init_rec = sr.Recognizer()

def SpeechTT():
    print("Recording shit")
    with sr.Microphone() as source:
        audio_data = init_rec.record(source, duration=5)
        try:
            speech = init_rec.recognize_google(audio_data)
            print("Recording finished")
            print("You said: " + str(speech))
            return speech
        except sr.UnknownValueError:
            Erroring = True
            return Erroring

def Speeching():
    while True:
        Text = SpeechTT()
        if Text == True:
            chatbot.catch()
        else:
            break
    
    return Text