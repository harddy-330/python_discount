# Ask the user for a file name
filename = input("Enter the name of the file to read: ")

try:
    # Try to open and read the file
    with open(filename, 'r') as file:
        content = file.read()

    # Change the content to uppercase
    new_content = content.upper()

    # Save to a new file
    new_filename = "new_" + filename
    with open(new_filename, 'w') as new_file:
        new_file.write(new_content)

    print("✅ Done! Your new file is:", new_filename)

except FileNotFoundError:
    print("❌ File not found. Please check the name and try again.")
except Exception as error:
    print("❌ Something went wrong:", error)