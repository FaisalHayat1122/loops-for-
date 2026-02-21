while True:
    choice = input("Choose operator (+, -, *, /) or Q/q to quit: ")

    if choice == "Q" or choice == "q":
        break

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if choice == "+":
        print(num1 + num2)
    elif choice == "-":
        print(num1 - num2)
    elif choice == "*":
        print(num1 * num2)
    elif choice == "/": 
        if num2 != 0:
            print(num1 / num2)
        else:
            print("Error: Division by zero")
    else:
        print("Invalid choice...")