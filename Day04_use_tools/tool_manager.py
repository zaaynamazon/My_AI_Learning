from tools import get_current_time, roll_dice, generate_password
def execute_tool(user_input):
    if "time" in user_input.lower():
        return "Current time now is: " + get_current_time()
    elif "dice" in user_input.lower():
        return "Rolling a dice... You rolled a " + str(roll_dice())
    elif "password" in user_input.lower():
        return "Generating a secure random password... " + generate_password()
    else:
        return None