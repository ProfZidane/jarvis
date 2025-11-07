import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Capture speech and convert it to text
def capture_speech(language="en-US"):
    # Use the default microphone as the audio source
    with sr.Microphone() as source:
        print("Say something...")
        
        # Adjust for ambient noise
        recognizer.adjust_for_ambient_noise(source)
        
        # Listen to the input from the microphone
        audio = recognizer.listen(source)

    try:
        # Recognize speech using Google Web Speech API (or any other API)
        text = recognizer.recognize_google(audio, language=language)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand the audio.")
        if language == "en-US":
            return "I could not understand what you said. Please repeat."
        else:
            return "Je n'ai pas compris ce que vous avez dit. Veuillez répétez s'il vous plait !"
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        if language == "en-US":
            return "Sorry, I could not reach the Google API. Please try again later."
        else:
            return "Désolé, je n'ai pas pu atteindre l'API Google. Veuillez réessayer plus tard."

""" # Call the function to capture speech
while True:
    voice_text = capture_speech("fr-FR")
    print(voice_text)
    if "met toi en pause" in voice_text:
        break
    else:
        continue """

