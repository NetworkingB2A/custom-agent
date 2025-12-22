from functions.get_file_content import get_file_content
from config import MAX_CHARS

lorem = get_file_content("calculator", "lorem.txt")
print(len(lorem))
print(lorem[MAX_CHARS:])

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
