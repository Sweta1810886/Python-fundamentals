a = int(input("Enter the value of a:"))
b = int(input("Enter the value of b:"))

#performing arithematic operations
sum = a+b
sub = a-b
multiply = a*b

print("Sum of a&b is:", a+b)
print("Difference of a&b is:", a-b)
print("Multiplication of a&b is:", a*b)
print("Division of a&b is:", a/b)

#assignment operator
a=a+5
print(a)

#comparison operator
print(a==b)
print(a>b)
print(a!=b)
print(a<b)

#logical operator
print(a>20 and b>30)
print(a>=20 or b<10)