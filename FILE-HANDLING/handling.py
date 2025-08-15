file_path = 'your_file.txt'  # Replace with your actual file name

with open("your_file.txt", 'r') as file:
    content = file.readlines()
    print(content)


with open("output.txt", "w") as file: 
    file.write("Hello, Python!")