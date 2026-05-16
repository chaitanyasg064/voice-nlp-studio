import speech_recognition as sr

r = sr.Recognizer()

print(sr.Microphone.list_microphone_names())

with sr.Microphone() as source:
    print("Speak now...")

    r.adjust_for_ambient_noise(source)

    audio = r.listen(source)

    print("Recognizing...")

    text = r.recognize_google(audio)

    print("You said:", text)