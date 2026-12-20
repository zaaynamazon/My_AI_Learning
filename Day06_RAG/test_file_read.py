from pathlib import Path
from file_read import read_file

file_name= "data/file_content.txt"
#file_name = Path(__file__).parent / "data" / "file_content.txt"

content = read_file(file_name)
print(f"Content of the file '{file_name}':\n{content}")