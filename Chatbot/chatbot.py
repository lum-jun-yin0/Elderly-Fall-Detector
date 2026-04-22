from wit import Wit
import random
import os
from Chatbot import STT, TTS

def everything(speech): #uses TTS to say what the function is given and gathers what the user says.
    TTS.Textts(speech)
    Text = witt()

    return Text

def catch(): #This takes out a random "I did not catch that" from a list of them and uses TTS to say it.
    speech = ["I did not catch that, could you please repeat?", "Sorry, could you say that again?", 
            "I didn’t quite hear you, would you mind repeating?", "Pardon me, I missed that, could you repeat it?", 
            "Could you please say that once more?", "Excuse me, I didn’t catch what you said.", "Would you mind going over that again?", 
            "I’m sorry, can you repeat what you just said?", "I didn’t get that—can you say it again?", "Could you please clarify what you just said?",
            "Pardon, could you repeat that for me?"]
    TTS.Textts(random.choice(speech)) #uses TTS to say shit :)

def witt(client = Wit("2PEKFDNYPL4NN3ESMBI5W2GILADTNHA7")): #Token for Wit(Chatbot))
    while True:
        resp = STT.Speeching() #This runs a STT function(refer to STT for more info)
        print("Response: " + resp)
        try:
            resp = client.message(resp) #Prompts the chatbot to predict what the person said was.
            print("Wit: "+ str(resp))
            resp_key = list(resp["entities"].keys())[0] #It is in a whole dictionary of stuff, so this whole 4 lines of code is to get the confidence and the body(what the model thinks abt they said) out of the response.
            entity = resp["entities"][resp_key][0]
            body = entity["body"] #Gets the body(what the chatbot thinks you said)
            confidence = entity["confidence"] #Gets the confidence lvls for code below this

            if confidence < 0.85: #If confidence is below 85%, it will tell you to repeat what you said.
                catch()
            else:
                print("Response: " + body) #Prints out what the chatbot thinks you said so can track what the person said.
            
            break

        except NameError: #Basically if the response itself is completely empty,(basically the STT returned nth due to it not knowing what you said) it will tell you to repeat what you said.
            catch()
    
    return body

def emergency(Text, blk, location, unit, postal): #This is to talk abt the user's info to the dispatcher
    print("Block: " + blk + "\nlocation: " + location + "\nunit: " + unit + "\npostal: " + postal)
    while True:
        if Text.lower() == "emergency" or Text.lower() == "restart": #If the dispatcher starts off with stuff like "911, what is your emergency" or "restart"(Due to the person wanting the chatbot to repeat what it said), the chatbot will start saying what it is supposed to say
            speech = f"This call is initiated by a chatbot and will not be able to give the patient any emergency treatment. There is an emergency at Block {blk}, {location}."
            TTS.Textts(speech)
            speech = f"The unit number is {unit}. The postal code is {postal}."
            TTS.Textts(speech)
            speech = "If you want to know what happened, please ask now, or if you need me to say it again, please say restart."
            Text = everything(speech)
            if Text.lower() != "restart": #Basically if the dispatcher says anything other than restart, it will start break out of this loop(the only reason why you would want the user to say in the loop is either the STT not catching what you said or you want the chatbot to repeat what you said)
                break
        else: #This is for the chatbot not catching what you said
            Text = None
            catch()
            Text = witt()
    
    return Text

def dispatch(name, Text): #For when the dispatcher wants more info on what happened.
    nono = False
    what = False
    while True:
        if Text.lower() == "dispatch" or what == True:
            speech = f"There is an elderly that is named {name} that fell down, that might have possibly gotten a concussion"
            TTS.Textts(speech)

            speech = "or is suffering from a heart condition. This is as much as the chatbot goes. Please say end to end the call"
            TTS.Textts(speech)

            speech = "or if you need me to relay the info once again, please say restart."
            everything(speech)

            if Text.lower() == "restart": #Asks whether dispatcher wants to fully restart or just repeat what it just said
                speech = "Do you want to completely restart or just want me to say this again? Say restart to completely restart."
                TTS.Textts(speech)
                speech = "if not just say a random word not related to restarting."
                Text = everything(speech)

                if Text.lower() == "restart": #Does a full restart for the chatbot.
                    nono = True
                    what = False
                    break

                elif Text.lower() == "end": #If you said end, it breaks the loop
                    break

                else: #To allow chatbot to repeat what it just said
                    what = True

            else: #Basically if you said smth else other than what is given, it asks you to repeat what you said.
                catch()
                Text = witt()

        elif Text.lower() == "end": #same as above but this is for when the loop restarts(since it asks for you to repeat what you said)
            break

        else: #Asks you to repeat what you said.
            Text = None
            catch()
            Text = witt()
    
    return Text, nono

def Chadgpt(name, blk, location, unit, postal): #Main function for the chatbot
    Text = witt() #Gathers what the dispatcher says.
    while True: #Loop cos of the full restart
        Text = emergency(Text, blk, location, unit, postal)
        Text, nono = dispatch(name, Text)
        if Text.lower() == "end": #Breaks out of the loop if you say "end"
            break
        elif nono == True: #Fully restarts by doing nothing if you asked the chatbot to fully restart.
            None
    Tru = True #This is confirmation that the chatbot has completed what it is assigned to do.
    return Tru