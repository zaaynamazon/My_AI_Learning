from datetime import datetime
def get_current_time():
    return datetime.now().strftime("%d-%m-%y %H:%M:%S %p")

print("current time is:", get_current_time())