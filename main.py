import cv2
import notebook_utils as utils
import numpy as np
from pathlib import Path
from ultralytics import YOLO
import openvino as ov
import gc
from Object_Detection import od
from Chatbot import chatbot, STT, TTS, user
from wit import Wit
import time
import random

#Using Openvino to run the model
core = ov.Core()

# Directory of the model
det_model_path = Path(f"Model/Actual/weights/best_openvino_model/best.xml") #This is the path to our model used
device = utils.device_widget() #Gets Device details
det_model = od.load_model(det_model_path, device.value, core) #Loads model

#Using Webcam(0 is Webcam by default)
source = 0

if __name__ == '__main__':
    #Runs Step 1
    df, index, name = user.open_file() #This runs the function inside of the user.py file to start the user identification process(refer to the file for more info.)
    block, location, unit, postal = user.information(df, index) #Gathers info in the dataframe gathered and puts them in variables

    #Step 2(Running OD)(Technically with chatbot)
    while True:
        Tru = False
        chad, cuh = od.run_object_detection(source=source, flip=isinstance(source, int), name = name, block = block, location = location, unit = unit, postal = postal, det_model=det_model) #This runs the Object detection function

        #Step 3(Chatbot):
        if cuh == True:
            break

        if chad == True:
            #Alert sounds
            num = random.randint(1,5) #This chooses a random number(all the alert .mp3 files are labelled 1-5)
            alert = "./Alert/" + str(num) + ".mp3" #This creates the path of the alert file in string format.
            say = "Please press escape if you did not fall down after the following message." 
            TTS.Textts(say) #This warns the user that they have to press escape if it is a false positive to escape this false positive.
            TTS.Textts_without(say) #This msg replays just in case the user did not catch it.
            TTS.play_audio(alert) #this plays the alert sound right after the warning.
            start = time.time()
            while True:
                key = cv2.waitKey(1) #This is to detect any key presses
                elapsed = time.time() - start #Acts like a stopwatch
                if elapsed > 5.0: #If 5s has passsed and the person did not respond, it will start calling the authorities(planned but not done yet.)
                    Tru = chatbot.Chadgpt(name, block, location, unit, postal)
                    break
                elif key == 27: #This is to restart the object detection if it was a false positive
                    print("This is the end of the prototype :)")
                    break
                
            if Tru == True: #Breaks out of the loop if it has called the police as we do not have live feed yet
                print("This is the end of the prototype :)")
                break