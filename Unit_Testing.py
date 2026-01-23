#Unit Testing

from Conversion_Calculator import C_to_K
from Conversion_Calculator import C_to_F
from Conversion_Calculator import F_to_C
from Conversion_Calculator import F_to_K
from Conversion_Calculator import K_to_C
from Conversion_Calculator import K_to_F


def try_C_to_K():
    try:
        assert C_to_K(45) == 318.15
        print("45 degrees Celcius is 318.15 degrees Kelvin.")
    except AssertionError:
        print("45 degrees Celcius was not 318.15 degrees Kelvin.")
    try:
        assert C_to_K(-27.8) == 245.35
        print("-27.8 degrees Celcius is 245.35 degrees Kelvin.")
    except AssertionError:
        print("-27.8 degrees Celcius was not 245.35 degrees Kelvin.")
    try:
        assert C_to_K(0) == 273.15
        print("0 degrees Celcius is 273.15 degrees Kelvin.")
    except AssertionError:
        print("0 degrees Celcius was not 273.15 degrees Kelvin.")

def try_C_to_F():
    try:
        assert C_to_F(45) == 113
        print("45 degrees Celcius is 113 degrees Fahrenheit.")
    except AssertionError:
        print("45 degrees Celcius was not 113 degrees Fahrenheit.")
    try:
        assert C_to_F(-27.8) == -18.04
        print("-27.8 degrees Celcius is -18.04 degrees Fahrenheit.")
    except AssertionError:
        print("-27.8 degrees Celcius was not -18.04 degrees Fahrenheit.")
    try:
        assert C_to_F(0) == 32
        print("0 degrees Celcius is 32 degrees Fahrenheit.")
    except AssertionError:
        print("0 degrees Celcius was not 32 degrees Fahrenheit.")
    try:
        assert C_to_F(-40) == -40
        print("-40 degrees Celcius is -40 degrees Fahrenheit.")
    except AssertionError:
        print("-40 degrees Celcius was not -40 degrees Fahrenheit.")

def try_F_to_C():
    try:
        assert F_to_C(45) == 7.222
        print("45 degrees Fahrenheit is 7.222 degrees Celcius.")
    except AssertionError:
        print("45 degrees Fahrenheit was not 7.222 degrees Celcius.")
    try:
        assert F_to_C(-27.8) == -33.222
        print("-27.8 degrees Fahrenheit is -33.222 degrees Celcius.")
    except AssertionError:
        print("-27.8 degrees Fahrenheit was not -33.222 degrees Celcius.")
    try:
        assert F_to_C(0) == -17.778
        print("0 degrees Fahrenheit is -17.778 degrees Celcius.")
    except AssertionError:
        print("0 degrees Fahrenheit was not -17.778 degrees Celcius.")
    try:
        assert F_to_C(32) == 0
        print("32 degrees Fahrenheit is 0 degrees Celcius.")
    except AssertionError:
        print("32 degrees Fahrenheit was not 0 degrees Celcius.")
    try:
        assert F_to_C(-40) == -40
        print("-40 degrees Fahrenheit is -40 degrees Celcius.")
    except AssertionError:
        print("-40 degrees Fahrenheit was not -40 degrees Celcius.")



def try_F_to_K():
    try:
        assert F_to_K(45) == 280.372
        print("45 degrees Fahrenheit is 280.372 degrees Kelvin.")
    except AssertionError:
        print("45 degrees Fahrenheit was not 280.372 degrees Kelvin.")    
    try:
        assert F_to_K(-27.8) == 239.928
        print("-27.8 degrees Fahrenheit is 239.928 degrees Kelvin.")
    except AssertionError:
        print("-27.8 degrees Fahrenheit was not 239.928 degrees Kelvin.")
    try:
        assert F_to_K(0) == 255.372
        print("0 degrees Fahrenheit is 255.372 degrees Kelvin.")
    except AssertionError:
        print("0 degrees Fahrenheit was not 255.372 degrees Kelvin.")


def try_K_to_C():
    try:
        assert K_to_C(300) == 26.85
        print("300 degrees Kelvin is 26.85 degrees Celcius.")
    except AssertionError:
        print("300 degrees Kelvin was not 26.85 degrees Celcius.")
    try:
        assert K_to_C(45) == -228.15
        print("45 degrees Kelvin is -228.15 degrees Celcius.")
    except AssertionError:
        print("45 degrees Kelvin was not -228.15 degrees Celcius.")
    try:
        assert K_to_C(-27.8) == -300.95
        print("-27.8 degrees Kelvin is -300.95 degrees Celcius.")
    except AssertionError:
        print("-27.8 degrees Kelvin was not -300.95 degrees Celcius.")
    try:
        assert K_to_C(0) == -273.15
        print("0 degrees Kelvin is -273.15 degrees Celcius.")
    except AssertionError:
        print("0 degrees Kelvin was not -273.15 degrees Celcius.")

def try_K_to_F():
    try:
        assert K_to_F(45) == -378.67
        print("45 degrees Kelvin is -378.67 degrees Fahrenheit.")
    except AssertionError:
        print("45 degrees Kelvin was not -378.67 degrees Fahrenheit.")
    try:
        assert K_to_F(300) == 80.33
        print("300 degrees Kelvin is 80.33 degrees Fahrenheit.")
    except AssertionError:
        print("300 degrees Kelvin was not 80.33 degrees Fahrenheit.")
    try:
        assert K_to_F(-27.8) == -509.71
        print("-27.8 degrees Kelvin is -509.71 degrees Fahrenheit.")
    except AssertionError:
        print("-27.8 degrees Kelvin was not -509.71 degrees Fahrenheit.")
    try:
        assert K_to_F(0) == -459.67
        print("0 degrees Kelvin is -459.67 degrees Fahrenheit.")
    except AssertionError:
        print("0 degrees Kelvin was not -459.67 degrees Fahrenheit.")

def main():
    try_C_to_F()
    try_C_to_K()
    try_F_to_C()
    try_F_to_K()
    try_K_to_C()
    try_K_to_F()

main()