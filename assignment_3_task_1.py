#Factorial of a number

def factorial_without_recurrsion(num):
    factorial = 1
    while num > 1:
        factorial *= num
        num -= 1
    return factorial

def factorial_with_recurrsion(num):
    if num == 1:
        return 1
    else:
        factorial = num * factorial_with_recurrsion(num-1)
        return factorial

user = int(input("Enter the number to find factorial:- "))
print(f"Factorial of number {user} without using recurrsion is {factorial_without_recurrsion(user)}")
print(f"Factorial of number {user} with using recurrsion is {factorial_with_recurrsion(user)}")