from functions.write_file import write_file

# test write_file

results = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"{results}")

results = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(f"{results}")

results = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(f"{results}")


