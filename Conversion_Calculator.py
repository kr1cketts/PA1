#to call this in terminal, type: python3 /Users/keiraricketts/Desktop/CS3/Conversion-Calculator/Conversion_Calculator.py

def calculator():
    print("")
    while True:
        unit1 = input("Initial unit? (C or F or K): ")
        if unit1 == "c" or unit1 == "C":
            print("")
            while True:
                unit2 = input("Second unit?: ")
                if unit2 == "k" or unit2 == "K":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of C?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    K = C_to_K(x)
                    print("")
                    print(str(x) + " degrees Celsius is " + str(K) + " degrees Kelvin.")
                    break
                if unit2 == "f" or unit2 == "F":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of C?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    F = C_to_F(x)
                    print("")
                    print(str(x) + " degrees Celsius is " + str(F) + " degrees Fahrenheit.")
                    break
                else:
                    print("Invalid input. Please input K or F.")
                    print("")   
            break
        if unit1 == "f" or unit1 == "F":
            print("")
            while True:
                unit2 = input("Second unit?: ")
                if unit2 == "k" or unit2 == "K":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of F?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    K = F_to_K(x)
                    print("")
                    print(str(x) + " degrees Fahrenheit is " + str(K) + " degrees Kelvin.")
                    break
                if unit2 == "c" or unit2 == "C":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of F?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    C = F_to_C(x)
                    print("")
                    print(str(x) + " degrees Fahrenheit is " + str(C) + " degrees Celsius.")
                    break
                else:
                    print("Invalid input. Please input K or C.")
                    print("")   
            break
        if unit1 == "k" or unit1 == "K":
            print("")
            while True:
                unit2 = input("Second unit?: ")
                if unit2 == "f" or unit2 == "F":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of K?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    F = K_to_F(x)
                    print("")
                    print(str(x) + " degrees Kelvin is " + str(F) + " degrees Fahrenheit.")
                    break
                if unit2 == "c" or unit2 == "C":
                    print("")
                    while True:
                        try:
                            x = float(input("What is the degree of K?: "))
                            break
                        except ValueError:
                            print("Please input a valid number.")
                    C = K_to_C(x)
                    print("")
                    print(str(x) + " degrees Kelvin is " + str(C) + " degrees Celsius.")
                    break
                else:
                    print("Invalid input. Please input F or C.")
                    print("")   
            break
        else:
            print("Invalid input. Please input C, F or K.")
            print("")

def C_to_K(x):
    return round(x + 273.15, 3)

def C_to_F(x):
    return round(x*9/5 + 32, 3)

def F_to_K(x):
    return round((x - 32)*5/9 + 273.15, 3)

def F_to_C(x):
    return round((x - 32)*5/9, 3)

def K_to_F(x):
    return round((x - 273.15)*9/5 + 32, 3)

def K_to_C(x):
    return round(x - 273.15, 3)

def main():
    while True:
        calculator()
        print("")
        while True:
            x = input("Would you like to convert again (y/n): ")
            if x == "n" or x == "N":
                print("")
                print("Have a great day! :)")
                exit()
            elif x == "y" or x == "Y":
                print("")
                break
            else:
                print("Please input y or n.")

if __name__ == "__main__":
    main()
