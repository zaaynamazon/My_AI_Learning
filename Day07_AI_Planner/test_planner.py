from planner import choose_tool 
## create a test for planner.py to test the choose_tool function. The test should check if the function returns the correct tool name based on the user input. For example, if the user input is "What is the current time?", the function should return "get_current_time". If the user input is "Roll a dice", the function should return "roll_dice". If the user input is "Generate a secure password", the function should return "generate_password". If the user input does not match any of the available tools, the function should return "none".

def test_choose_tool():
    print(choose_tool("What is the current time?"))
    print(choose_tool("Roll a dice"))
    print(choose_tool("Generate a secure password"))
    print(choose_tool("I want to fly to the moon"))
    

test_choose_tool()
    
