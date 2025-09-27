a=eval(input("Enter first number:"))
b=eval(input("Enter second number: "))
while(True):
    choice=int(input('''Enter
            1 to add
            2 to subtract
            3 to multiply
            4 to divide
            5 to exit'''))

    match choice:
        case 1: print("Sum is ",a+b)
        case 2: print("Difference is ",a-b)
        case 3: print("Product is ",a*b)
        case 4: print("Division is ",a/b)
        case _: break
