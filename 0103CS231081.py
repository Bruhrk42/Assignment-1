
#Basic If - Else Problems:



'''
#1. WAP to check weather a number is positive negative or zero
x = float(input("Enter no. "))

if x > 0:
    print("No. is positive")
elif x == 0:
    print("0 is neither negative or positive")
else:
    print("No. is negative")
'''




'''
#2. WAP to check weather number is even or odd

x = float(input("Enter no. "))

if x % 2 == 0:
    print("No. is even")
elif x == 0:
    print("Neither odd nor even")
else:
    print("No. is odd")
'''



'''
#3. WAP to check if a given year is leap year or not

x = int(input("Enter Year to check: "))

if (x % 4 == 0 and x % 100 != 0) or x % 400 == 0:
        print(f"{x} is a Leap Year")
else:
    print("Not a leap year")
'''



'''
#4. WAP to find greatest of 2 numbers

x = int(input("Enter first num: "))
y = int(input("Enter second num: "))

if x>y:
    print(f"{x} is greater than {y}")
else:
    print(f"{y} is greater than {x}")

'''



'''
#5. WAP to check whether a person is eligible to vote or not

age = int(input("Enter age : "))

if (age >= 18):
    print("Eligible to vote")
else:
    print("Not eligible to vote")
'''



'''
#6. WAP to check whether a given character is a vowel or consonant
vowels = "Aeiouaeiou"
x = input("Enter an alphabet: ")

if x in vowels:
    print(f"{x} is a vowel")
else:
    print(f"{x} is a consonant")
'''



'''
#7. WAP a program to check whether a no. is divisible by 5
x = int(input("Enter no. to check divisibility: "))
if x % 5 == 0:
    print(f"{x} is divisible by 5")
else:
    print(f"{x} is not divisible by 5")
'''



'''
#8.WAP to determine wheter a given number is singledigit , two digit or more than 2
count = 0
x = int(input("Enter number: "))
original = x
while x > 0:
    x //= 10
    count = count + 1
print(f"No. of digits in {original} is {count}")
'''




'''
#9. WAPto check wheter a student has passed or failed (pass marks = 40)

marks = float(input("Enter marks : "))

if marks >= 40:
    print("PASSED")
else:
    print("FAILED")
'''



'''
#10. WAP to find whether the entered number is a multiple of both 3 and 7
x = float(input("Enter number: "))
if (x%3==0) and (x%7==0):
    print(f"{x} is divisible by 3 and 7")
else:
    print(f"{x} is not divisible by 3 and 7")

'''


# Ladder If & Nested If:

# Q.1

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)

# Q.2

age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif 13 <= age <= 19:
    print("Teenager")
elif 20 <= age <= 59:
    print("Adult")
else:
    print("Senior")

Q.3

marks = int(input("Enter marks: "))

if 90 <= marks <= 100:
    grade = "A"
elif 75 <= marks <= 89:
    grade = "B"
elif 50 <= marks <= 74:
    grade = "C"
elif 35 <= marks <= 49:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

Q.4

a = int(input("Enter side1: "))
b = int(input("Enter side2: "))
c = int(input("Enter side3: "))

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")

Q.5
ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Symbol")

Q.6

units = int(input("Enter units consumed: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print("Electricity Bill =", bill)


Q.7

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
if d > largest:
    largest = d

print("Largest number is:", largest)


Q.8

year = int(input("Enter year: "))

if year % 100 == 0:
    if (year % 400 == 0):
        print("Century Leap Year")
    else:
        print("Century but Not a Leap Year")
else:
    print("Not a Century Year")

Q.9

bmi = float(input("Enter BMI value: "))

if bmi < 18.5:
    print("Underweight")
elif 18.5 <= bmi <= 24.9:
    print("Normal")
elif 25 <= bmi <= 29.9:
    print("Overweight")
else:
    print("Obese")

Q.10

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a < b:
    if a < c:
        print("Smallest:", a)
    else:
        print("Smallest:", c)
else:
    if b < c:
        print("Smallest:", b)
    else:
        print("Smallest:", c)


For Loop:

Q.1

for num in range(100, 1000):
    s = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        s += digit ** 3
        temp //= 10
    if s == num:
        print(num, end=" ")

Q.2

n = int(input("Enter how many prime numbers you want: "))
count = 0
num = 2

while count < n:
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)
        count += 1
    num += 1

Q.3

for i in range(1, 501):
    if i % 3 == 0:
        s = 0
        for digit in str(i):
            s += int(digit)
        if s <= 10:
            print(i)

Q.4

n = int(input("Enter height: "))

for i in range(1, n + 1):
    print("*" * i)

Q.5

s = input("Enter a string: ").lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"
found = True

for letter in alphabet:
    if letter not in s:
        found = False
        break

if found:
    print("It's a pangram!")
else:
    print("Not a pangram.")

Q.6

for i in range(2, 100):
    is_prime1 = True
    is_prime2 = True

    for j in range(2, i):
        if i % j == 0:
            is_prime1 = False
            break

    for k in range(2, i + 2):
        if (i + 2) % k == 0:
            is_prime2 = False
            break

    if is_prime1 and is_prime2:
        print(f"({i}, {i + 2})")

Q.7

n = int(input("Enter the value of n: "))

for i in range(1, n + 1):
    temp = i
    digit_sum = 0
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    if digit_sum != 0 and i % digit_sum == 0:
        print(i)


Q.8

n = int(input("Enter number of rows: "))

for i in range(n):
    num = 1
    print(" " * (n - i), end="")
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()

Q.9

n = int(input("Enter n: "))
s = 0

for i in range(1, n + 1):
    s += i ** 2

print("Sum =", s)


Q.10

n = int(input("Enter the value of n: "))

for num in range(1, n + 1):
    temp = num
    sum_fact = 0

    for digit_char in str(temp):
        digit = int(digit_char)
        fact = 1
        for i in range(1, digit + 1):
            fact *= i
        sum_fact += fact

    if sum_fact == num:
        print(num)

While Loop:


Q.11

num = int(input("Enter number: "))

rev = 0
temp = num
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

prime = True
if rev < 2:
    prime = False
else:
    i = 2
    while i * i <= rev:
        if rev % i == 0:
            prime = False
            break
        i += 1

print("Reverse =", rev)
if prime:
    print("Reversed number is Prime")
else:
    print("Reversed number is Not Prime")


Q.12

total = 0

while total <= 100:
    num = int(input("Enter a number: "))
    temp = num
    digit_sum = 0

    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp //= 10

    total += digit_sum

print("Sum of digits exceeded 100. Program stopped.")


Q.13

num = input("Enter a number: ")

if num[0] == '0':
    print("Not a Duck number (starts with 0)")
else:
    i = 0
    found_zero = False
    while i < len(num):
        if num[i] == '0':
            found_zero = True
            break
        i += 1

    if found_zero:
        print("It's a Duck number!")
    else:
        print("Not a Duck number")

Q.14

num = int(input("Enter a number: "))

while num != 1 and num != 4:
    temp = num
    sum_sq = 0
    while temp > 0:
        digit = temp % 10
        sum_sq += digit * digit
        temp //= 10
    num = sum_sq

if num == 1:
    print("It's a Happy number!")
else:
    print("Not a Happy number.")


Q.15

num = int(input("Enter number: "))
i = 2
largest = 1

while i <= num:
    if num % i == 0:
        largest = i
        num //= i
    else:
        i += 1

print("Largest prime factor =", largest)


Q.16

while True:
    s = input("Enter a string: ")
    if s == s[::-1]:
        print("Palindrome entered! Exiting...")
        break

Q.17

num = int(input("Enter a number: "))

while num >= 10:
    temp = num
    digit_sum = 0
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    num = digit_sum

print("Digital root is:", num)


Q.18

n = int(input("Enter number: "))

while n != 1:
    print(n, end=" ")
    if n % 2 == 0:
        n //= 2
    else:
        n = 3*n + 1
print(1)


Q.19.

num = int(input("Enter a number: "))
sq = num * num
temp = sq
count = 0

# Count number of digits in square
while temp > 0:
    count += 1
    temp //= 10

# Try splitting the square at different positions
found = False
for i in range(1, count + 1):
    divisor = 10 ** i
    left = sq // divisor
    right = sq % divisor
    if right > 0 and left + right == num:
        found = True
        break

if found or num == 1:
    print("It's a Kaprekar number!")
else:
    print("Not a Kaprekar number.")


Q.20

balance = 1000  # initial balance

while True:
    print("\nATM Menu")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)
    elif choice == 2:
        amt = int(input("Enter deposit amount: "))
        balance += amt
        print("Deposited. New Balance =", balance)
    elif choice == 3:
        amt = int(input("Enter withdrawal amount: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn. New Balance =", balance)
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Thank you for using ATM!")
        break
    else:
        print("Invalid choice")








