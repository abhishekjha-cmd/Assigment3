
def factorial(n):
    a = 1
    for i in range(1, n + 1):  
        a *= i
    return a


b = 5
print(f"The factorial of {b} is:", factorial(b))
