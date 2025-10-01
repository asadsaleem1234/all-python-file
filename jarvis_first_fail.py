import speech_recognition as sr
import webbrowser

def Haffsa():
    url = 'https://www.youtube.com/results?search_query=motu+patlu'
    webbrowser.open(url)

def recognize_speech_from_mic():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()


    with microphone as source:
        print("Please speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing speech...")
        text = recognizer.recognize_google(audio)
        if (text == 'motu patlu'):
            Haffsa()
        if (text == 'Motu Patlu'):
            Haffsa()
        if (text == 'motu patlu'):
            Haffsa()
        else:
            print(f"You said: {text}")
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
    except sr.RequestError:
        print("Sorry, the service is unavailable.")

if __name__ == "__main__":
    recognize_speech_from_mic()
