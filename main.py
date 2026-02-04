import speech_recognition as sr #pip install speechrecognition pyaudio
#pip install setuptools
import webbrowser #its a built in module dont need to install
import pyttsx3 #its a package to convert text to speech (pip install pyttsx3)
recognizer=sr.Recognizer()
ttsx=pyttsx3.init()
def speak(text):
    ttsx.say(text)
    ttsx.runAndWait()    
if __name__=="__main__":
    speak("Hey mam how may i help you")
# pip install pocketsphinx
