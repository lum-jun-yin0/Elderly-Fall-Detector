from gtts import gTTS
import pyaudio
import pyglet
import time

def remove_file(filename): #Function to remove .mp3 file when needed, to prevent conflict in the code(sometimes mp3 file becomes unable to overwrite idk why) also, it is a try except shit cos I dw the code to stop if there isnt a .mp3 file
    try:
        os.remove(filename)
    except:
        None

def Textts(say, filename = "./Chatbot/temp.mp3"):
    remove_file(filename)

    tts = gTTS(text=say)
    tts.save(filename)

    music = pyglet.media.load(filename, streaming=False)
    music.play()

    time.sleep(music.duration)

    remove_file(filename)

def play_audio(filename):
    music = pyglet.media.load(filename, streaming=False)
    music.play()

    return music

def Textts_without(say, filename = "./Chatbot/temp.mp3"):
    remove_file(filename)

    tts = gTTS(text=say)
    tts.save(filename)

    music = pyglet.media.load(filename, streaming=False)
    music.play()