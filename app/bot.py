
def process_msg(sender, message):

    if message == "1":
        print(f"{sender} you chose Ask Question.")

    elif message == "2":
        print(f"{sender} you chose Quote leads.")
    
    elif message == "3":
        print(f"{sender} you chose Help.")
    
    elif message == "4":
        print(f"{sender} you chose Support.")
    
    else:
        return False
    
    return True

