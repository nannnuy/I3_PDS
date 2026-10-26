# a. Compute hours, minutes and seconds, then print the sentence shown below.
total_seconds = 9875
hour = total_seconds // 3600
minute = (total_seconds % 3600) // 60
second = total_seconds % 60
print(f"{total_seconds} seconds = {hour} h {minute} min {second} s")

# b. Check your answer: rebuild the total from the three parts and print whether it equals total_seconds.
check = (hour * 3600) + (minute * 60) + second
print(f"Check : {check == total_seconds}")

#c. Test your code with 3600, 59 and 86399 seconds.
for sec in (3600, 59, 86399):
    hour_sec = sec // 3600
    minute_sec = (sec % 3600) // 60
    second_sec = sec % 60
    print(f"{sec} seconds = {hour_sec} h {minute_sec} min {second_sec} s")
