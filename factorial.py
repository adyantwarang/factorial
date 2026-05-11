def factorial(x): 
    '''This is a function to find the factorial of a number'''

    if x == 0 or x == 1: 
        return 1
    else: 
        return x * factorial(x-1)

print(factorial.__doc__)
print("\nFactorial of 0:",factorial(0))
print("Factorial of 1:",factorial(1))
print("Factorial of 2:",factorial(2))
print("Factorial of 5:",factorial(5))
print("Factorial of 10:",factorial(10))

