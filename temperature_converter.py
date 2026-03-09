def main_menu():
    print("""
press a to convert from Fahrenheit to Celsius 
press b to convert from Celsius to Fahrenheit
press c to convert from Kelvin to Celsius
press d to convert from Celsius to Kelvin 
press e to convert from Kelvin to Fahrenheit
press f to convert from Fahrenheit to Kelvin
press q to quit
          """)

def convert_fahreneit_to_celsius():
    fahreneit = float(input("enter fahreneit degree: "))
    celsius = (fahreneit-32)/1.8
    print(f"Degree in celsius: {celsius}")

def convert_celsius_to_fahreneit():
    celsius = float(input("enter celsius degree: "))
    fahreneit = (celsius*1.8)+32
    print(f"Degree in fahreneit: {fahreneit}")
    
def convert_kelvin_to_celsius():
    kelvin = float(input("enter kelvin degree: "))
    celsius = kelvin - 273.15
    print(f"Degree in celsius: {celsius}")

def convert_celsius_to_kelvin():
    celsius = float(input("enter celsius degree: "))
    kelvin = celsius + 273.15
    print(f"Degree in kelvin: {kelvin}")

def convert_kelvin_to_fahreneit():
    kelvin = float(input("enter kelvin degree: "))
    fahreneit = (kelvin-273.15)*1.8+32
    print(f"Degree in fahreneit: {fahreneit}")

def convert_fahreneit_to_kelvin():
    fahreneit = float(input("enter fahreneit degree: "))
    kelvin = (fahreneit-32)*(5/9)+273.15
    print(f"Degree in kelvin: {kelvin}")

while True:
    main_menu()
    option = str(input("please enter a valid option: "))
    match option:
        case 'a':
            convert_fahreneit_to_celsius()
        case 'b':
            convert_celsius_to_fahreneit()
        case 'c':
            convert_kelvin_to_celsius()
        case 'd':
            convert_celsius_to_kelvin()
        case 'e':
            convert_kelvin_to_fahreneit()
        case 'f':
            convert_fahreneit_to_kelvin()
        case 'q':
            exit()
        case _:
            print("Please enter a valid option !!")