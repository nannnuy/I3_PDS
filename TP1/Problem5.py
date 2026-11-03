def letter_grade(score):
    if score <= 100 and score >= 97:
        return "A+"
    elif score >= 90 and score < 97:
        return "A"
    elif score >= 80 and score < 90:
        return "B"
    elif score >= 70 and score < 80:
        return "C"
    elif score >= 60 and score < 70:
        return "D"
    elif score >= 0 and score < 60:
        return "F"
    else:
        return "Invalid"

# (a) Test your function with the list [99, 90, 85.5, 72, 60, 59.9, -5, 101] and print the results aligned as below.

for score in [99, 90, 85.5, 72, 60, 59.9, -5, 101]:
    print(f"{score:5} -> {letter_grade(score)}")