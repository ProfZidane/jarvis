import pyttsx3

def text_to_speech(text, language):
    engine = pyttsx3.init()  # Initialize the TTS engine
    # Set properties before adding anything to speak
     # Set default voice based on language
    if language == 'fr-FR':
        # French voice
        voice_id = "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_FR-FR_HORTENSE_11.0"
    elif language == 'en-US':
        # English voice
        voice_id = "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_ZIRA_11.0"
    else:
        print("Language not supported. Defaulting to English.")
        voice_id = "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_ZIRA_11.0"

    # Set the voice to the specified language
    engine.setProperty('voice', voice_id)
    engine.say(text)          # Queue the text to be spoken
    engine.runAndWait()       # Wait until the speech is finished

""" LANGUAGE_CODE = "fr-FR"
text = "Bonjour, ceci est une conversion texte en parole utilisant pyttsx3 !"
text_to_speech(text, LANGUAGE_CODE) """