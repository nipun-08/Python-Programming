a=int(input("Enter hypotenuse"))
b=int(input("Enter base"))
c=int(input("Enter perpendicular"))
if(a**2==(b**2+c**2)):
    print("It is right angled triangle")
else:
    print("It is not a right angled triangle")

s=(a+b+c)/2
area=(s*(s-a)*(s-b)*(s-c))**0.5
print("Area of triangle using using Heron's formula is",area)