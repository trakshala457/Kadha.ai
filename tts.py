from gtts import gTTS


def text_to_speech(text, filename="story.mp3"):
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(filename)
    return filename