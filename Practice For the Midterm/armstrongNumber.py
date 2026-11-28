
num = 153
temp = num
total = 0

while num > 0:
    digit = num % 10
    total = total + digit ** 3
    num = num // 10

if total == temp:
    print("Armstrong")
else:
    print("Not Armstrong")
