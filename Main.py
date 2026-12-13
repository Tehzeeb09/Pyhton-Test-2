def add(a , b):
    return a + b
def subtract(a, b):
    return a - b
def mulitply(a, b):
    return a * b
def divide(a, b):
    return a / b

def main():
    print("Choose any operator: ")
    print("1. Add (+)")
    print("2. Subtract(-)")
    print("3. Multiply (*)")
    print("4. Divide(/)")
    choice = input("Enter your choice (1/2/3/4): ")

    if choice not in ['1', '2', '3', '4']:
        print("Invalid operator. Please select a valid operator. Thank you")
        return

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid number. Please enter valid input/number")
        return
    if choice in ['1']:
        result = add(num1, num2)
        print(f"Result is: {num1} + {num2} ={result}")
    elif choice in ['2']:
        result = subtract(num1, num2)
        print(f"The result is: {num1} + {num2} = {result}")
    elif choice in ['3']:
        result = mulitply(num1, num2)
        print(f"The result is: {num1} * {num2} = {result}")
    elif choice in ['4']:
        try:
            result = divide(num1, num2)
            print(f"Result is: {num1} / {num2} = {result}")
        except ZeroDivisionError:
            print("Cannot be divided by zero")
if __name__ == "__main__":
    main()