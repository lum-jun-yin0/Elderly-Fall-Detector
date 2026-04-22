from Chatbot import chatbot, user

df, index, name = user.open_file() #This runs the function inside of the user.py file to start the user identification process(refer to the file for more info.)
block, location, unit, postal = user.information(df, index) #Gathers info in the dataframe gathered and puts them in variables
chatbot.Chadgpt(name, block, location, unit, postal)