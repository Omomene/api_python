temp = input("Input the temperature you like to convert? (e.g., 45F, 102C etc.) : ")

if temp[-1].upper() == "C":
    c = float(temp[:-1])
    f = (c * 9/5) + 32
    print(f"The temperature in Fahrenheit is {f} degrees.")
elif temp[-1].upper() == "F":
    f = float(temp[:-1])
    c = (f - 32) * 5/9
    print(f"The temperature in Celsius is {c} degrees.")
else:
    print("Invalid input.")
