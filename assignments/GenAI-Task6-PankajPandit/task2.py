# Task 2: Bill calculator with error handling
#Given a list of product price:
# prices = [120, 350, 'abc', 500, -200, 800]
# write code that:
# 1. iterates through the list
# 2. Tries to add only valid (positive numerical ) prices to the total
# 3. Handles:
# TypeError if value is not a number 
# Custom exception using raise ValueError("Negative price not allowed")
# Prints the running total 
# Expected behaviour :
# Skip invalid items but continue processing 

prices = [120,350, 'abc', 500, -200, 800]
total = 0

for price in prices:
    try:
        if not isinstance(price,(int,float)):
            raise TypeError("Price must be a number")
        elif price <0:
            raise ValueError("Negative price not allowed")
        total += price
        print(f"Running total: {total}")
    except TypeError as e:
        print(e)
    except ValueError as e:
        print(e)

print(f"Final bill: {total}")