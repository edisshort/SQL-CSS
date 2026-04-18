def validate_input(user_input):
    blacklist = ["'", ";", "--", "OR", "AND", "UNION", "SELECT"]
    
    for word in blacklist:
        if word.lower() in user_input.lower():
            return False
    
    return True