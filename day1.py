# Python Baseline Practice

# Q1. Check Prime Number
n = int(input("Enter a number: "))

if n <= 1:
    print("Not Prime")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")


# Q2. Reverse a Number
n = int(input("Enter a number: "))
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print("Reversed number:", reverse)


# Q3. Check Palindrome String
s = input("Enter a string: ")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# Q4. Find Largest Element in a List
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest element:", largest)


# Q5. Character Frequency
s = input("Enter a string: ")
frequency = {}

for i in s:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

print("Character frequency:", frequency)