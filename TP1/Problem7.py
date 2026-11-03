def digit_sum(n):
    sum = 0
    while n > 0:
        digit = n % 10
        n //= 10
        sum += digit
    return sum

def reverse_digits(n):
    reversed_num = 0
    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n //= 10
    return reversed_num

def is_palindrome(n):
    return n == reverse_digits(n)

# (a) Test the three functions with 2026, 12321 and 9875.
for num in [2026, 12321, 9875]:
    print(f"Number: {num}, Digit Sum: {digit_sum(num)}, Reversed: {reverse_digits(num)}, Is Palindrome: {is_palindrome(num)}")

# (b) Count how many palindromes there are from 10 to 999.
count = 0
for i in range(10, 1000):
    if is_palindrome(i):
        count += 1
print(f"Number of palindromes from 10 to 999: {count}")
