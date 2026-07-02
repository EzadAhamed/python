a = int(input("Enter Your Number: "))
c = str(input("enter the operaters: "))

match c:
    case '+':
        b = int(input("Enter Your Number: "))
        print("a + b = ", a + b)

    case '-':
        b = int(input("Enter Your Number: "))
        print("a - b = ", a - b)
    
    case '*':
        b = int(input("Enter Your Number: "))
        print("a * b = ", a * b)
    
    case '/':
        b = int(input("Enter Your Number: "))
        print("a / b = ", a / b)
    
    case _:
        print("invalid choice")
        