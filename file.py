# file.py
# Assignment: File Handling and Exception Handling

# PART 1: File Read & Write #
try:
    # Step 1: Read input.txt
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Step 2: Modify content (convert to uppercase)
    modified_content = content.upper()

    # Step 3: Write modified content into output.txt
    with open("output.txt", "w") as outfile:
        outfile.write("-- MODIFIED CONTENT --\n")
        outfile.write(modified_content)

    print("✅ File successfully read and modified content written to 'output.txt'")

except FileNotFoundError:
    print("❌ Error: 'input.txt' does not exist. Please create the file first.")

# PART 2: Error Handling Lab #
try:
    # Ask user for a file to open
    filename = input("\nEnter the filename you want to open: ")

    with open(filename, "r") as f:
        data = f.read()
        print("\n📖 File content:\n")
        print(data)

# Handle errors
except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the name and try again.")

except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
