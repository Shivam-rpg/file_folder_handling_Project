reverse = 0
if num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10
print(f"The reverse of the number is {reverse}")