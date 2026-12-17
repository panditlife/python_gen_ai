"""
Task 4: File reader with exception handling
1. Ask the user for a filename
2. Try to open and read the file
3. Handle:
File not found error
Permission Error
4. If successful , print the first three lines of the file.
5. Use finally to print 
file operation permitted
"""

filename = input("Enter the filename: ")
try:
    with open(f"assignments/GenAI-Task6-PankajPandit/res/{filename}.txt","r") as file:
        lines = file.readlines()
except FileNotFoundError:
    print("File not found.")
except PermissionError:
    print("You do not have permission to access this file.")
else:
    for line in lines[:3]:
        print (line.strip())
finally:
    print("File operation permitted")        
