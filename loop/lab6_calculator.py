def calculator():
    while True:
        print("Select an option:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("q. Quit\n")
        choice = input("Enter your choice (1/2/3/4/q): ")

        if choice in ('1', '2', '3', '4'):
            print(f"You selected option {choice}.")
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            if choice == '1':
                result = num1 + num2
            elif choice == '2':
                result = num1 - num2
            elif choice == '3':
                result = num1 * num2
            elif choice == '4':
                if num2 != 0:
                    result = num1 / num2
                else:
                    print("Error: cannot divide by zero.")
                    continue
            print(f"Result: {num1} {choice} {num2} = {result}")
        elif choice == 'q':
            print("You selected option q")
            print("Bye!")
            break
        else:
           ("Invalid choice")

if __name__ == "__main__":
    calculator()