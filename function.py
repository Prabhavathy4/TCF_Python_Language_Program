# Program: Calculate factorial using function

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num = int(input("Enter a number to find factorial: "))
print(f"Factorial of {num} = {factorial(num)}")
