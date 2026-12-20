from datetime import datetime
import random
import secrets, string
def get_current_time():
    return datetime.now().strftime("%d-%m-%y %H:%M:%S %p")



def roll_dice():
    return random.randint(1, 6)

def generate_password(length=12):
    """Generate a secure random password."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password
    