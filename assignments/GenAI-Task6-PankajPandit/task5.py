"""
Task 5: Mini Program: Safe Shopping cart
Create a program that:
1. Has a cart list -> cart =[]
2. Runs a loop asking user to enter prices
3. Stops when user enters 'q'
4. Inside the loop:
convert input to float
Handle ValueError if user enters invalid input
Raise custom exception if price is negative
5. At the end print:
Total items
Total bill
"""

cart = []

while True:
    user_input = input("Enter Price or 'q' to quit")
    if user_input.lower() == 'q':
        break

    try:
        price = float (user_input)
        if price<0:
            raise ValueError("Negative price is not allowed")
        cart.append(price)
    except ValueError as e:
        print(e)

print(f"Total items: {len(cart)}")
print(f"Total bill: {sum(cart)}")