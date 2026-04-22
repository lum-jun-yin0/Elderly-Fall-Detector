#This is to gather USER INFO
import pandas as pd
import numpy as np

def check(item, yesyes): #Checks if you typed in smth valid.
    if item == "": #Asks you to fill in the field
        print("This field is required.")
    else: #Confirms whether what you said is correct.
        print(f"Is this Info correct?\n{item}")
        yesyes = yesno() #Checks whether you said yes or no.
    return yesyes #Returns back yes or no.

def yesno():
    while True:
        try:
            item = str(input("Yes or No?\n"))
            if item.lower() == "yes" or item.lower() == "no": #Checks if you said yes or no
                break
            else: #If not, tells u to reanswer.
                print("You have incorrectly answered.")
        except:
            print("You have incorrectly answered.")
    return item

def checking(cap, word): #Basically checks whether what you said is correct or nah
    yesyes = "no"
    while yesyes.lower() == "no":

        if cap == True:
            name = str(input(word)).title() #Need to make it all string so shit doesnt mess up(like capitalise(if it tries to cap a int ofc its gonna fail))
        else:
            name = str(input(word)).upper()

        yesyes = check(name, yesyes)
    
    return name

#Gathers User Info
def gather():
    print("This is to gather information to tell the authorities in case of emergencies.")
    name = checking(True, "Please enter your name:\n") #False and True is whether I use capitalize or I make everything upper case respectively
        
    print("Now, we move on to your location.")

    block = checking(False, "Enter your block number(Do not include eg. 'block', 'blk' in here):\n")
    location = checking(True, "Enter your location:\n")
    unit = checking(False, "Enter your unit number:\n")
    postal = checking(True, "Please enter your postal code:\n")

    if "singapore" not in postal.lower(): #Adds Singapore to postal code if its not inside
        postal = "Singapore " + postal

    #Creates a dataframe containing all the info to save to a csv file for future use(all the : just means it's creating diff columns for each of the variables.)
    df = pd.DataFrame({"Name": [name], "Block": [block], "Location": [location], "Unit Number": [unit], "Postal Code": [postal]}) 

    file_name = "./Chatbot/did.txt"
    with open(file_name, 'w') as file: #Creates a .txt file that says "User exists" for confirmation later down the line when they run the code repeatedly
        file.write("User exists.")     #(So they dont gotta redo this process again and again)
    
    return df, name

def user_exist():
    old_df = pd.read_csv("./Chatbot/User_Info.csv") #Reads the csv file and keeps it in a dataframe format.
    print("We have detected that you might be an existing user.\nIs any of these your info?\n")
    print(old_df)

    while True:
        try:
            yes = str(input("Yes or No?\n"))
            if yes.lower() == "yes" or yes.lower() == "no":
                None
            else:
                print("You have incorrectly answered.")
            
            if yes.lower() == "yes":
                print("Alright.")
                break

            elif yes.lower() == "no":
                print("Alright, executing setup phase")
                break
        except:
            print("You have incorrectly answered.")
    
    return old_df, yes

def open_file():
    shit = False
    try:
        text = open("./Chatbot/did.txt", "r")
        content = text.read()
        
        if "User exists." in content:
            old_df, yes = user_exist() #Loads in the existing csv file

            if yes.lower() == "no": #Look at user exist function, it runs the gather function above
                df, name = gather()
                df = pd.concat([old_df, df]) #Merges the 2 dataframes tgt so we have a unified csv file containing info so we dont erase the previous info.
                df.to_csv("User_Info.csv", index=False) #saves the modified dataframe as a csv file
            else:
                if len(old_df) > 1:
                    while True: #Should be pretty self exp, but it basically asks for the name, so we know which one is the correct one to be used(if there is more than 1 entry in the csv file.)
                        name = str(input("Could you please enter your name so we can use it when contacting the authorities?\n")).title()
                        if old_df['Name'].eq(name).any():
                            break #if u didnt alr know, break breaks the while true loop, so we can continue with the shit
                        else:
                            print("Name was not found, please re enter the name again.")
                else:
                    specific = old_df.iloc[0]
                    name = specific["Name"]
                df = old_df #Uses the current one, as no changes are made

        else:
            shit = True
    
    except:
        shit = True

    finally:
        if shit == True:
            df, name = gather()
            df.to_csv("User_Info.csv", index=False)
    
        index = np.where(df["Name"] == name) #Finds the exact index of the dataframe to be used to know their exact info.
        index = index[0][0]

        return df, index, name #Returns the dataframe to be used for the chatbot ltr

def information(df, index): #Gets all the info needed(since for one of the 3 ways it could go in the previous function, it doesnt provide the info for all the other stuff other than name, I made this function to gather that info from the dataframe.)
    specific = df.iloc[index] #Gets the specific row using iloc, since we alr have the positional index for shit :)
    block = specific["Block"] #Gets the string and stuff used for all of this info
    location = specific["Location"]
    unit = specific["Unit Number"]
    postal = specific["Postal Code"]

    return block, location, unit, postal #Returns the variables back