name = "Yean Selaronan"
age = 19
major = "Data Science"
gpa = 4.0
is_scholar = True

# a. Print a profile card exactly like the one below. The GPA must always show 2 decimals (hint: f"{gpa:.2f}").
print("="*45)
print(f"Name       : {name}")
print(f"Age        : {age}")
print(f"Major      : {major}")
print(f"GPA        : {gpa:.2f}")
print(f"Scholar    : {is_scholar}")

# b. Below the card, print every value followed by the name of its type, using type(value).__name__.
print("="*45)
for value in (name, age, major, gpa, is_scholar):
    print(repr(value), "->", type(value).__name__)

# c. Re-assign age = "20" and print type(age) again. What does this tell you about dynamic typing?
age = "20"
print(type(age).__name__)