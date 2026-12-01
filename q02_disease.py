# Q2: Convert Fahrenheit to Celsius and apply the assignment's screening rules.

temperature_f = float(input("Body temperature (F): "))
platelet_count = int(input("Platelet count: "))
fever_days = int(input("Days of fever: "))
skin_rash = input("Skin rash (y/n): ").strip().lower()

temperature_c = (temperature_f - 32) * 5 / 9
print(f"Temperature: {temperature_c:.1f} C")

if temperature_c >= 38 and platelet_count < 100000:
    print("HIGH risk: go to a hospital today")
elif temperature_c >= 38 and (fever_days >= 3 or skin_rash == "y"):
    print("MODERATE risk: get a blood test")
elif temperature_c >= 37.5:
    print("Mild fever: rest and drink fluids")
else:
    print("No fever")