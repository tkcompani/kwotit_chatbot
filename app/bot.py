
user_state = [
    {"sender": "", "state": ""}
]

def process_msg(sender, message):

    user_state[0]["sender"] = f"{sender}"

    if message == "Hi" or message == "Hello" or message == "Hey":
        user_state[0]["state"] = "MAIN_MENU"
        return f"Welcome {sender} to Kwotit! How can i help you today:\n1. Ask a question\n2. Quote leads\n3. Help\n4. Get support"

    elif message == "1":
        user_state[0]["state"] == "ASK_QUESTION"
        return f"{sender} what's your question?"
    
    elif message == "2":
        user_state[0]["state"] = "QUOTE_LEADS"
        return f"{sender} i will get your up to date leads list now!"
    
    elif message == "3":
        user_state[0]["state"] = "HELP"
        return f"{sender} how may i help you?"
    
    elif message == "4":
        user_state[0]["state"] = "SUPPORT"
        return f"{sender} the support team will contact you sson!"
    
    else:
        return f"You chose what i don't understand yet, sorry!"

