#Task 1: safe division utility
# Write a program that :
# 1. Takes two inputs from user numerator and denominator
# 2. Uses try -except to handle :
# ValueError (if input is not number)
# ZeroDivisionError (if denominator = 0)
# 3. if no error occurs , print the result inside the else block 
# 4. In the finally block print : "operation complete"

try:
    numerator = float(input("Enter Numerator\n"))
    denominator = float(input("Enter Denominator\n"))

    result = numerator/denominator
except ValueError:
    print("Error:Please enter valid numbers")

except ZeroDivisionError:
    print("Error:The Denominator is 0")
else:
    print(f"The result is:{result}")
finally:
    print("Operation Complete")
