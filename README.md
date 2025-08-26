# 📂 File Handling and Exception Handling in Python

## 📌 Assignment Overview
This project demonstrates how to work with **files** and handle **exceptions** in Python.  

It is divided into two main parts:
1. **File Read & Write Challenge 🖋️**  
   - Read content from `input.txt`.  
   - Convert all text to uppercase.  
   - Save the modified content into a new file `output.txt`.  
   - Print a success message once done.  

2. **Error Handling Lab 🧪**  
   - Ask the user for a filename.  
   - Try to open and display the content of the file.  
   - Handle errors gracefully:  
     - If the file does not exist (`FileNotFoundError`).  
     - If the user has no permission (`PermissionError`).  
     - If any other unexpected error occurs (`Exception`).  

---

## 📁 Files in this Project
- **`input.txt`** → The sample file with at least 5 lines of text.  
- **`output.txt`** → The file that will store the modified content.  
- **`main.py`** → Python script containing both challenges (file handling & exception handling).  
- **`README.md`** → Documentation for the project.  

---

## 🚀 How to Run
1. Clone this repository or download it.  
2. Open the project in **VS Code** (or any editor).  
3. Make sure `input.txt` exists with some sample text (at least 5 lines).  

### Run the program:
```bash
python file.py

📝 Example Workflow
Part 1: File Read & Write

input.txt content:
Hello world!
python is fun
file handling is easy
exception handling is powerful
let's code!

After running, output.txt will contain:
-- MODIFIED CONTENT --
HELLO WORLD!
PYTHON IS FUN
FILE HANDLING IS EASY
EXCEPTION HANDLING IS POWERFUL
LET'S CODE!

Part 2: Error Handling

If you type input.txt → File opens successfully.

If you type wrongfile.txt →
❌ Error: The file does not exist. Please check the name and try again.

If you try to open a restricted file →
❌ Error: You don’t have permission to read this file.


👨‍💻 Author: Tijani Ridwan Oluwaseun




