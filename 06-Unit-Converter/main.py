
def km_to_miles():
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"{km} km = {miles} miles")
    
def miles_to_km():
    miles = float(input("Enter distance in miles: "))
    km = miles * 1.60934
    print(f"{miles} miles = {km} km")
    
def celsius_to_fahrenheit():
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9/5) + 32
    print(f"{c}°C = {f}°F")
    
def fahrenheit_to_celsius():
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5/9
    print(f"{f}°F = {c}°C")
    
    

while True:
    
    print("===Unit Converter===")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Exit")
    
    
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number between 1–5.")
        continue

    
    if choice == 1:
        km_to_miles()
    
    elif choice == 2:
        miles_to_km()
        
    elif choice == 3:
        celsius_to_fahrenheit()
        
    elif choice == 4:
        fahrenheit_to_celsius()
    
    elif choice == 5:
        print("Exiting the program!")
        break
    
    else:
        print("Invalid choice, Enter 1 to 5: ")
        continue
    
    while True:
        c = input("Do you want to convert again? (y/n): ").lower()
        
        if c == "y":
            break
        elif c == "n":
            print("Exiting the program!")
            exit()
        else:
            print("Invalid choice Enter y or n: ")
        
   