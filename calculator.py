while True :
    print ("\n CALCULATOR MENU")
    print("1) ADDITION" )    #displaying the menu 
    print("2) SUBTRACTION ")
    print("3) MULTIPLICATION ")
    print("4) DIVISION ")
    print("5) EXIT PROGRAM ")
    choice = input("Choose an option: ")
    if choice == "1":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 + num2  #addition
        print(f"The sum of {num1} and {num2} is: {result}")
    elif choice == "2":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 - num2 #subtraction
        print(f"The difference of {num1} and {num2} is: {result}")
    elif choice == "3":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 * num2 #multiplication    
        print(f"The product of {num1} and {num2} is: {result}")
    elif choice == "4":
        num1 = float(input("Enter first number or Dividend: "))
        num2 = float(input("Enter second number or Divisor: "))
        if num2 != 0:  #division if secand number is not zero
            result = num1 / num2
            print(f"The quotient of {num1} and {num2} is: {result}")
        else:           #divison is not posible bcz second number is zero
            print("Error: Division by zero is not allowed.")
    elif choice == "5":
        print("Exiting program. Thank you! ")
        break
    else:
        print("Invalid choice. Please try again.")
    print("Thank you!")
    print()    