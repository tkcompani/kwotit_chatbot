
#state of users - storage
user_states = {
"sender": {
    "state": "MAIN_MENU",
    }
}

def process_msg(sender, message):

    #init new users - using an in-memory dict...
    if sender not in user_states:
        user_states[sender] = {
            "state": "MAIN_MENU"
        }

    #some vars
    state = user_states[sender]["state"]

    if message == "Hi" or message == "Hello" or message == "Hey" or message == "menu":
        user_states[sender]["state"] = "MAIN_MENU"
        return f"Welcome {sender} to Kwotit! How can i help you today:\n1. Ask a question\n2. Quote leads\n3. Help\n4. Get support\n\n\tCall 'menu' anytime you want to see this message!"

    elif message == "1":
        user_states[sender]["state"] = "ASK_QUESTION"
        return f"{sender} what's your question?"
    
    elif message == "2":
        user_states[sender]["state"] = "QUOTE_LEADS"
        return f"{sender} i will get your up to date leads list now!"
    
    elif message == "3":
        user_states[sender]["state"] = "HELP"
        return f"{sender} how may i help you?"
    
    elif message == "4":
        user_states[sender]["state"] = "SUPPORT"
        return f"{sender} the support team will contact you soon!"
    
    else:
        #while True:
        if state == "MAIN_MENU":
            return f"{sender} please select a valid response option!"
        elif state == "ASK_QUESTION":
            return f"{sender} your question has been received!"
        elif state == "QUOTE_LEADS":
            return "Your leads are being delivered soon!"
        elif state == "HELP":
            return f"{sender} i have received your help request!"
        elif state == "SUPPORT":
            return "The support team will contact you, please excercise patience."

