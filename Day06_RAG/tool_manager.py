from tools import get_current_time, roll_dice, generate_password, read_file     
def execute_tool(user_input):
    if "time" in user_input.lower():
        return "Current time now is: " + get_current_time()
    elif "dice" in user_input.lower():
        return "Rolling a dice... You rolled a " + str(roll_dice())
    elif "password" in user_input.lower():
        return "Generating a secure random password... " + generate_password()
    elif "read file" in user_input.lower():
        file_path = user_input.lower().split("read file")[-1].strip()
        return read_file(file_path)
    elif "explain file" in user_input.lower():
        file_path = user_input.lower().split("explain file")[-1].strip()
        return read_file(file_path)
    elif "summarize file" in user_input.lower():
        file_path = user_input.lower().split("summarize file")[-1].strip()
        return read_file(file_path)
    elif "analyze file" in user_input.lower():
        file_path = user_input.lower().split("analyze file")[-1].strip()
        return read_file(file_path)
    elif "ask" in user_input.split(maxsplit=2)[0].lower():
        #my input is ask project.txt what is the name of project.
        file_path = user_input.split(maxsplit=2)[1]
        return read_file(file_path)
    else:
        return None