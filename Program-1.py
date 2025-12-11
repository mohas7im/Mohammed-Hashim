while True:
            
    while True:
        a_input=input("Enter the first number: ")
        try:
            a=float(a_input)
            break
        except ValueError:
            print(f"{a_input} is not a valid number ")
        
    while True:
        b_input=input("enter the second number : ")
        try:
            b=float(b_input)
           
            break
        except ValueError:
            print(f"{b_input} is not a valid number ")

    while True:
        operator= input("enter the operator (+ - / *) :")
        if operator in ["+","-","/","*"]:
            break
        else:
            print("Error Please enter a valid operator")


    if operator == "+":
        final=a+b
    elif operator =="-":
        final=a-b
    elif operator =="*":
        final=a*b
    elif operator == "/":
        try:
            final=a/b
        except ZeroDivisionError:
            print("Number cannot divide with zero")
            continue
            
            
   
    print("Result: ", final)

    turnonoff=input("Do u want to continue? yes/no :").lower()

    if turnonoff in ["no","n"] :
        print("calculator turned off")
        break
