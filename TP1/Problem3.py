def celsius_to_fahrenheit(c, round_to=1):
    f = c * 9 / 5 + 32
    return f

def fahrenheit_to_celsius(f, round_to=1):
    c = (f-32) * 5 / 9
    return c

print("\n  °C  |   °F")
print("------+-------")
# a. Use a for loop with range(0, 101, 20) to print the conversion table below.
for c in range(0, 101, 20):
    print(f"{c:5} | {celsius_to_fahrenheit(c):6}")

# b. Convert 98.6 °F (normal body temperature) to Celsius.
print("98.6 °F =", fahrenheit_to_celsius(98.6), "°C")

# c. Convert 37 °C to Fahrenheit and back again. Do you get 37.0?
print("Round trip 37 °C:", fahrenheit_to_celsius(celsius_to_fahrenheit(37)))

# d. Call one function with round_to=3. Why is a default argument useful here?
print(fahrenheit_to_celsius(223, round_to=3))