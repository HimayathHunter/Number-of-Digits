num = int(input("Enter a number: "))

count = 0
n = abs(num)  # handle negative numbers too

while n != 0:
    n = n // 10
    count += 1

# Special case if number is 0
if num == 0:
    count = 1

print("Number of digits:", count)