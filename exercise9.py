import os
from gtts import gTTS
from playsound import playsound

names_list = ["Farhan", "Himanshu", "Rehan", "Adnan"]

for name in names_list:
    message = f"Thank you {name}"
    print(f"Speaking: {message}")
    
    # 1. Generate the audio
    tts = gTTS(text=message, lang='en', slow=False)
    
    # 2. Save it to a temporary file
    file_name = "temp_voice.mp3"
    tts.save(file_name)
    
    # 3. Play the audio directly through Python
    playsound(file_name)
    
    # 4. Clean up the file so it can be overwritten safely in the next loop
    os.remove(file_name)
