
while True:
    choice = input("Do you want to calculate? (yes/no): ")

    if choice == "no":
        print("Goodbye!")
        break

    elif choice == "yes":
        num1 = int(input("Enter first number: "))
        operator = input("Choose an operation +, -, *, /: ")
        num2 = int(input("Enter second number: "))

        if operator == "+":
            print("Answer:", num1 + num2)

        elif operator == "-":
            print("Answer:", num1 - num2)

        elif operator == "*":
            print("Answer:", num1 * num2)

        elif operator == "/":
            if num2 != 0:
                print("Answer:", num1 / num2)
            else:
                print("Error: Cannot divide by zero")

        else:
            print("Invalid choice")

    else:
        print("Please enter yes or no")