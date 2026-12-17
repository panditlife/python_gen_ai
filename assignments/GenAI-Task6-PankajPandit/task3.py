"""
Task 3: Custom Exception: Age Validator
1. write function check_age(age) that:
Raises custom exception ValueError ("Age must be between 1 and 120") if age is out of range
2. your main code :
Take age input from user.
Use try except to catch and print the custom error message.
"""

def check_age(age:int|float)->int|float|None:
    if age<1 or age>120:
        raise ValueError("Age must be between 1 and 120")
    return age

try:
    age = int(input("Enter your age: "))
    check_age(age)
except ValueError as e:
    print (e)
else :
    print(f"Valid age: {age}")