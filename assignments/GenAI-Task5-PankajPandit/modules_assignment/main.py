import Math_utils
from Math_utils import square
import string_utils
import shop_package.discount as disc
import shop_package.billing as bill
from shop_package.billing import calculate_total


a= 10
b= 10
n=2
print(f"{a} + {b} = {Math_utils.add(a,b)}")
print(f"{a} - {b} = {Math_utils.subtract(a,b)}")
print(f"square of {n} : {square(n)}")



text = "My name is pankaj"
print(f"first letter capitalized for each word: {string_utils.capitalize_words(text)}")
print(f"reverse of string is : {string_utils.reverse_string(text)}")
print(f"word count is: {string_utils.word_count(text)}")


print(f"price after applying discount of 10 percent to 1000: {disc.apply_discount(1000,10)}")
print(f"toatal of 100,200,300 is : {calculate_total([100,200,300])}")
print(f"applying tax of 5 percent on 100 rupees : {bill.apply_tax(100)}")

