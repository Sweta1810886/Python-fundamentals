n = int(input("Enter a number:"))
fact= 1

if(n<0):
    print("Factorial doesn't exist for negative numbers.")
else:
    for i in range(1, n+1):
        fact = fact*i
    print(f"The factorial of {n} is: ",fact)