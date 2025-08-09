import gradio as gr
from gtts import gTTS
import os
def text_to_speech(text):
    tts=gTTS(text)
    filepath="output.mp3"
    tts.save(filepath)
    return filepath
#to create application
demo=gr.Interface(fn=text_to_speech,inputs="text",outputs="audio",title="text to speech")
demo.launch()