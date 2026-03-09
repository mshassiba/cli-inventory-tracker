def main_menu():
    print("""
press a to add two numbers 
press s to subtract two numbers
press m to multiply two numbers
press d to divide two numbers 
press e to raise a number to a power
press q to quit
          """)

def addition():
    num1 = float(input("please enter first number (float): "))
    num2 = float(input("please enter second number (float): "))
    print(f"Result: {num1+num2}")

def subtraction():
    num1 = float(input("please enter first number (float): "))
    num2 = float(input("please enter second number (float): "))
    print(f"Result: {num1-num2}")

def multiplication():
    num1 = float(input("please enter first number (float): "))
    num2 = float(input("please enter second number (float): "))
    print(f"Result: {num1*num2}")

def division():
    num1 = float(input("please enter first number (float): "))
    num2 = float(input("please enter second number (float): "))
    print(f"Result: {num1/num2}")

def exponentiation():
    num1 = float(input("please enter first number (float): "))
    num2 = float(input("please enter second number (float): "))
    print(f"Result: {num1**num2}")

while True:
    main_menu()
    option = str(input("please enter a valid option: "))
    match option:
        case 'a':
            addition()
        case 's':
            subtraction()
        case 'm':
            multiplication()
        case 'd':
            division()
        case 'e':
            exponentiation()
        case 'q':
            exit()
        case _:
            print("Please enter a valid option !!")