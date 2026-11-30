def factorial(n):
    if n == 0: # base case
        return 1
    else: # recursive case
        return n * factorial(n-1)

n = int(input("Give an integer: "))
print(f"Factorial of {n} is {factorial(n)}")
