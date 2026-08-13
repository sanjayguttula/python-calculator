number_1=int(input("enter a number:"))
number_2=int(input("enter a number:"))
operator=input("give operator:")

if operator == "+":
    print(f"addition of two numbers:{number_1 + number_2}")
elif operator == "-":
    print(f"subtracton of two numbers:{number_1 - number_2}")
elif operator == "*":
    print(f"multiplication of two numbers:{number_1 * number_2}")
elif operator == "/":
    print(f"division of two numbers:{number_1 / number_2}")
else:
    print(" invalid ")

