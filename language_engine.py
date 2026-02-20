from googletrans import Translator
from gtts import gTTS

translator = Translator()

def translate_telugu(text):
    try:
        translated = translator.translate(text, dest='te')
        return translated.text
    except:
        return "Translation failed"

def generate_voice_english(text):
    filename = "english_voice.mp3"
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    return filename

def generate_voice_telugu(text):
    filename = "telugu_voice.mp3"
    tts = gTTS(text=text, lang='te')
    tts.save(filename)
    return filename