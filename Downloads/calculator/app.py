def calculator():
    print("Simple Calculator")
    print("-----------------")
    
    while True:
        try:
            a = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /): ")
            b = float(input("Enter second number: "))

            if op == '+':
                print(f"Result: {a + b}")
            elif op == '-':
                print(f"Result: {a - b}")
            elif op == '*':
                print(f"Result: {a * b}")
            elif op == '/':
                print(f"Result: {a / b}" if b != 0 else "Error: Division by zero")
            else:
                print("Invalid operator!")

        except ValueError:
            print("Invalid input! Please enter numbers only.")

        if input("\nCalculate again? (y/n): ").lower() != 'y':
            break

calculator()