import speech_recognition as sr

def main():
    # Initialize recognizer
    recognizer = sr.Recognizer()

    # Use the microphone as the source for input
    with sr.Microphone() as source:
        print("Please say something:")
        # Listen for the first phrase and extract it into audio data
        audio_data = recognizer.listen(source)
        print("Recognizing...")

        try:
            # Recognize speech using Google Web Speech API
            text = recognizer.recognize_google(audio_data)
            print("You said:", text)
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio")
        except sr.RequestError:
            print("Could not request results; check your network connection")

if __name__ == "__main__":
    main()
