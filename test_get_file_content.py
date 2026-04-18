from functions.get_file_content import get_file_content

# test get_file_content
#results = get_file_content("calculator", "lorem.txt")
#print(f"{results}")

results = get_file_content("calculator", "main.py")
print(f"{results}")

results = get_file_content("calculator", "pkg/calculator.py")
print(f"{results}")

results = get_file_content("calculator", "/bin/cat")
print(f"{results}")

results = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"{results}")

