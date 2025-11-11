def calculator():
    try:
        x1 = int(input()) # Enter first integer
        x2 = int(input()) # Enter second integer
        operator = input() # Enter an operator (+, -, *, /)

        if operator == '+':
            res = x1 + x2
        elif operator == '-':
            res = x1 - x2
        elif operator == '*':
            res = x1 * x2
        elif operator == '/':
            if x2 == 0:
                print("Error: Division by zero is not allowed.")
                return
            res = x1 / x2
        else:
            print("Error: Invalid operator. Please use +, -, *, or /.")
            return
        
        print(f"{res:.2f}") # Print the result formatted to 2 dp

    except ValueError:
        print("Error: Invalid input. Please enter numeric values.")


calculator()