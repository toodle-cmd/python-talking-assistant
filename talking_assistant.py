import win32com.client as w
from datetime import datetime
speaker = w.Dispatch("SAPI.SpVoice")

name = input("enter your name : ")

speaker.speak("hello"+ name)

print("what should I say ? ")
speaker.speak("what should I say ? ")

message = input()
if "time" in message.lower():
    current_time = datetime.now().strftime("%I:%M %p")
    print("the current time is :" + current_time)
    speaker.speak("the current time is " + current_time)
else:
    print("Sorry, I don't know this question.")
    speaker.speak("Sorry, I don't know this question.")
    