num = int(input("Enter number: "))
temp = num
rev = 0

while temp > 0:
    rev = rev * 10 + (temp % 10)
    temp //= 10

if rev == num:
    print(num, "is Palindrome")
else:
    print(num, "is Not Palindrome")
