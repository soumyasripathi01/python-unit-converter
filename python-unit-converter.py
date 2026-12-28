#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Unit Converter Project
# Converts Length, Weight, and Temperature


# ---------- LENGTH CONVERSIONS ----------

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def meters_to_feet(meters):
    return meters * 3.28084

def feet_to_meters(feet):
    return feet / 3.28084


# ---------- WEIGHT CONVERSIONS ----------

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def grams_to_kg(grams):
    return grams / 1000


# ---------- TEMPERATURE CONVERSIONS ----------

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    return celsius + 273.15


# ---------- INPUT VALIDATION ----------

def get_number():
    while True:
        value = input("Enter a number: ").strip()

        if value == "":
            print("Error: Input cannot be empty!")
            continue

        try:
            return float(value)
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# ---------- MAIN MENU ----------

def main():

    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length Conversion")
        print("2. Weight Conversion")
        print("3. Temperature Conversion")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n--- LENGTH CONVERSION ---")
            print("1. Kilometers to Miles")
            print("2. Miles to Kilometers")
            print("3. Meters to Feet")
            print("4. Feet to Meters")

            option = input("Choose conversion (1-4): ").strip()

            if option not in ["1", "2", "3", "4"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = km_to_miles(number)
                print(f"{number} km = {result:.2f} miles")

            elif option == "2":
                result = miles_to_km(number)
                print(f"{number} miles = {result:.2f} km")

            elif option == "3":
                result = meters_to_feet(number)
                print(f"{number} meters = {result:.2f} feet")

            else:
                result = feet_to_meters(number)
                print(f"{number} feet = {result:.2f} meters")

        elif choice == "2":
            print("\n--- WEIGHT CONVERSION ---")
            print("1. Kilograms to Pounds")
            print("2. Pounds to Kilograms")
            print("3. Grams to Kilograms")

            option = input("Choose conversion (1-3): ").strip()

            if option not in ["1", "2", "3"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = kg_to_pounds(number)
                print(f"{number} kg = {result:.2f} pounds")

            elif option == "2":
                result = pounds_to_kg(number)
                print(f"{number} pounds = {result:.2f} kg")

            else:
                result = grams_to_kg(number)
                print(f"{number} grams = {result:.2f} kg")

        elif choice == "3":
            print("\n--- TEMPERATURE CONVERSION ---")
            print("1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            print("3. Celsius to Kelvin")

            option = input("Choose conversion (1-3): ").strip()

            if option not in ["1", "2", "3"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = celsius_to_fahrenheit(number)
                print(f"{number} °C = {result:.2f} °F")

            elif option == "2":
                result = fahrenheit_to_celsius(number)
                print(f"{number} °F = {result:.2f} °C")

            else:
                result = celsius_to_kelvin(number)
                print(f"{number} °C = {result:.2f} K")

        elif choice == "4":
            print("Thank you for using the Unit Converter!")
            break

        else:
            print("Invalid menu choice! Please select 1-4.")


# ---------- RUN PROGRAM ----------

if __name__ == "__main__":
    main()

