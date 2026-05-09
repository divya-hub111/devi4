'''def welcome(name):
    print("Welcome,", name)
welcome("divyadevi")

def square(number):
    return number * number
print(square(2))


import math
def area_of_circle(radius):
    return math.pi * radius * radius
r = 4
print("area of circle:",area_of_circle(r))'''

def withdraw(balance, amount):
    # Check if amount is multiple of 100
    if amount % 100 != 0:
        return "Withdrawal amount must be a multiple of 100"

    # Check if balance is sufficient
    if amount > balance:
        return "Insufficient balance"

    # Deduct amount
    balance -= amount
    return f"Withdrawal successful. Remaining balance: {balance}"



balance = 10000

print(withdraw(balance, 1200))  
print(withdraw(balance, 1250))  
print(withdraw(balance, 6000))  
