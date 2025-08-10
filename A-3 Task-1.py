def factorial(n):
    facto=1
    for i in range(n,0,-1):
        facto*=i
    return facto

num=int(input("Enter a number: "))
print(f"The factorial of {num} is: {factorial(num)}.")