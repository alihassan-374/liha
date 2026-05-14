import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
   engine.say(text)  
   engine.runAndWait()

# def processcommand(command): a
#    if ("open google" in command.lower()):
#      webbrowser.open("https://google.com")
#    elif ("open facebook" in command.lower()):
#      webbrowser.open("https://facebook.com")
#    elif ("open wikipedia" in command.lower()):
#      webbrowser.open("https://wikipedia.com")
#    elif ("open chatgpt" in command.lower()):
#      webbrowser.open("https://openAI.com")
#    elif ("open linkedin" in command.lower()):
#      webbrowser.open("https://linkedin.com")
#    elif ("open instagram" in command.lower()):
#      webbrowser.open("https://instagram.com")
#    elif ("open youtube" in command.lower()):
#       webbrowser.open("https://youtube.com")


if __name__ == "__main__":
   engine.say("initialing liha ......")  
   engine.runAndWait()
   while True:
     r = sr.Recognizer()
      
      
     
     try:
        with sr.Microphone() as source:
          print("listening..")
          audio = r.listen(source , timeout= 5,phrase_time_limit=1)
        print("Recognizing......")
        command =  r.recognize_google(audio)
        if (command.lower() == "liha"):
          engine.say("yes boss")  
          engine.runAndWait()  
            # for command
        with sr.Microphone() as source:
           print("liha active.....")
           audio = r.listen(source)
           print("Recognizing......")
           command =  r.recognize_google(audio)
           engine.say("doing boss")  
           engine.runAndWait()
           len_command = len(command)
           try:
             webname= command[5:len_command]
             if (webname in command):
                 webbrowser.open(f"https://{webname}.com")
          #   processcommand(command)
             engine.say("done boss")  
             engine.runAndWait()
           except TypeError as t:
            print("kindly speak \" open {website name}\"")        


         

     except Exception as e:
        print("Error; {0}".format(e))



