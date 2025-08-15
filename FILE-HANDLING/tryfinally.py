file = None

try:
    file = open("your_file.txt", "r")
    data = file.read()
    print(data)  # Show the content
except FileNotFoundError:
    print("File not found.")
finally:
    if file is not None:
        file.close()