def safe_int(text):
    try:
        return int(float(text.strip()))
    except ValueError:
        return None

a = safe_int(input("Enter the first number: "))
b = safe_int(input("Enter the second number: "))

if a is None or b is None:
    print("Oops! Please enter valid numbers (like 5, -3 or 2.7).")
else:
    print(f"The sum is {a + b}")