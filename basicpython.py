#print("coding".find("d"))

#arr = [0] * 5

#for i in range(5):
    #print(str(arr[i]) + " ")
    
#a = "hello"
#print(a[4: :-1])
#string_input = input()
#n = len(string_input) - 1
#print(string_input[n])

# Arthimatic operators-
# +, -, *, /, //, %, **

"""a = 12
b = 4
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)"""

# Assignment Operators-

"""a = 45

a += 4
print(a)
a -= 5
print(a)

a *= 2
print(a)

a /= 2
print(a)

a //= 3
print(a)

a %= 2
print(a)"""


"""
print(126 > 130)
print((456==456) != (235== 236))
print(12< 10 or 45 == 56 or 69>70 or 15 != 13)
print(True and bool(0))
"""

"""price = int(input("Enter price: "))
quantity = int(input("Enter quantity: "))
total = price * quantity
print(total)
"""
"""
# print the greatest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("greater is a :", a)
else:
    print("greater is b :", b) 
"""
""" Question1 - Write a program to find the greatest of two numbers.
a = float(input("please tell the first number :"))
b = float(input("please tell the second number :"))       

if a>b:
    print(f"{a} is greater than {b}")
elif a<b:
    print(f"{b} is greater than {a}")
else:
    print(f"{a}both are equal{b}")
    """ 


"""#Question2 - greet using gender(m,f)

gen = input("Please tell your gender in charater(m,f)- ")

if gen == 'm':
    print("Hello Sir how are you")
    
else:
    print("hello maam how are you")
"""

"""#Question 3 - greet using gender(m,f)

gen = input("Please tell your gender in charater(m,f)- ")

if gen == 'm' or gen == 'M':
    print("Hello Sir how are you")

elif gen == 'F' or gen == 'f':
    print("hello maam how are you")    
    
else:
    print("invalid input tell in charater(m,f)") """ 
    
#Question 4 - find the number is even or odd

"""a = int(input("please tell your number :"))

if a%2 == 0:
    print(f"{a} is even number")
else:
    print(f"{a} is odd number")  """
    
    
#Question 5 - eligibility for voting

"""name = input("Please tell your name :")
age = int(input("Please tell your age :"))

if age >= 18:
    print(f"Congratulations {name} you are eligible for voting")
else:
    print(f"{name} are eligible after {18-age} years") """
    
# Question 6 - print the weekend day using number

"""day = int(input("Please tell the number of day :"))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid input please tell the number between 1 to 7") """
    
# Question 7 - print the greatest of three numbers using nested if else statement


"""a = int(input("Please tell the first number :"))
b = int(input("Please tell the second number :"))
c = int(input("Please tell the third number :"))

if a > b:
    if a > c:
        print(f"{a} is greatest number")
    elif a == c:
        print(f"{a} and {c} both are equal number")    
    else:
        print(f"{c} is greatest number")
elif a == b and a == c:
    print(f"{a} , {b} and {c} all are equal number")        
else:
    if b > c:
        print(f"{b} is greatest number")
    elif b == c:
        print(f"{b} and {c} both are equal number")    
    else:
        print(f"{c} is greatest number")"""
        
# Question 8 - print the leap year

"""year = int(input("Please tell the year :"))
if year % 100 == 0 and year % 400 == 0:
    print(f"{year} is a leap year")
elif year % 100 != 0 and year % 4 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")"""
    
    
# Question 9 - print the shop discount calculator

"""bill = int(input("Please tell the total amount :"))

if bill >= 1000:
    discount = bill * 0.1
    print(f"Congratulations you got 10% discount and your total bill is {bill-discount}")
elif bill >= 5000:
    discount = bill * 0.2
    print(f"Congratulations you got 20% discount and your total bill is {bill-discount}")
else:
    print(f"Sorry you are not eligible for discount and your total bill is {bill}") """
    

# Question 10 - check the character is vowel or consonant

"""char = input("Please tell the character :")

if char in 'aeiouAEIOU':
    print(f"{char} is a vowel")
elif char.isalpha():
    print(f"{char} is a consonant")
else:
    print(f"{char} is not a valid input") """
    

# print  the reverse number using if-else
"""num = int(input("Please tell the number :"))
reverse = 0
if num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10
print(f"The reverse of the number is {reverse}") """

# print the middle character of the string

"""str = input("Please tell the string :")
n = len(str)
if n % 2 == 0:
    middle1 = str[n//2 - 1]
    middle2 = str[n//2]
    print(f"The middle characters are {middle1}")
else:
    middle = str[n//2]
    print(f"The middle character is {middle}") """
    

# sum of natural numbers using for loop
"""n = int(input("please tell the number:"))
sum = 0
for i in range(1, n+1):
    sum = sum + i 
print(sum) """

# factorial number suing for loop
"""n = int(input("please tell the number:")) 
factorail = 1
for i in range(1, n+1):
    factorail = factorail * i
print(factorail)"""

# sum of even and odd number using for loop  
"""n = int(input("please tell the number:"))
sum_even = 0
sum_odd = 0
for i in range(1, n+1):
    if i % 2 == 0:
        sum_even = sum_even + i
    else:
        sum_odd = sum_odd + i
print(f"The sum of even number is {sum_even}")
print(f"The sum of odd number is {sum_odd}")"""

# print the factor using loops
"""n = int(input("please tell the number:"))
for i in range(1, n+1):
    if n % i == 0:
        print(i) """

# print the sum of factor using loops        
"""n = int(input("please tell the number:"))
sum = 0
for i in range(1, n+1):
    if n % i == 0:
        sum = sum + i
        
print(f"the sum of factor is {sum}")"""        
        
          
"""a = int(input("please tell the number:"))
sum = 0
a = abs(a)

for i in range(a):
    rem = a % 10
    sum = sum + rem
    a = a // 10
print(f"The sum of digit is {sum}")"""

# count the uppercase and lowercase character in the string
"""text = input("please tell the string:")
count_upper = 0
count_lower = 0
for char in text:
    if char.isupper():
        count_upper = count_upper + 1
    elif char.islower():
        count_lower = count_lower + 1
print(f"The number of uppercase character is {count_upper}")
print(f"The number of lowercase character is {count_lower}")"""


#count the even odd digit in the number
"""num = int(input())
num = abs(num)

count_even = 0
count_odd = 0
for i in range(1, len(str(num))+1):
    rem = num % 10
    if rem % 2 == 0:
        count_even += 1
    else:
        count_odd += 1
    num = num // 10
print(f"Even: {count_even}")
print(f"Odd: {count_odd}")"""

"""a = int(input("please tell the number:"))
reverse = 0
while a>0:
    rem = a % 10
    reverse = reverse*10  + rem
    a = a // 10
print(f"The reverse of the number is {reverse}")"""

"""add = 0
while True:
    num = int(input("Enter a number: \n"))
    
    if num == 0:
        break
    add = add + num
print(f"The sum of the number is {add}")"""

# List comprehension
"""a = [1,2 ,4,"hello", True, 3.14]# store the different type of data in the list
print(a)"""

"""a = [1, 2, 3, 4, 5]
sum = 0
for i in a:
    sum = sum + i
print(f"The sum of the list is {sum}")
print(f"average of the list is {sum/len(a)}")"""

"""a = [10, 45, 67, 85, 93, 11]
largest = a[0]
index = 0
for i in range(len(a)):
    if a[i] > largest:
        largest = a[i]
        index = i
print(f"{largest} at {index}") """

"""a = [10, 45, 67, 85, 93, 11, 91]
max = a[0]
max2 = a[0]
idex = 0
idex2 = 0
for i in range(len(a)):
    if a[i] > max:
        max2 = max
        idex2 = idex
        max = a[i]
        idex = i
    elif a[i] > max2:
        max2 = a[i]
        idex2 = i
print(f"largest is {max} at {idex}")
print(f"second largest is {max2} at {idex2}")"""

"""a = [10, 45, 67, 85, 93, 11, 91]
for i in range(len(a)-1):
    if a[i]<a[i+1]:
        continue
    else:
        print("The list is not sorted")
        break
else:
    print("The list id Sorted")"""
    
    
"""a = [10, 45,36, 28, 20,16]
for i in range(len(a)-1):
    a[i],a[i+1] = a[i+1], a[i] 
print(a)"""

"""k = int(input())
a = [10, 45,36, 28, 20,16]
for i in range(k):
    for i in range(len(a)-1):
        a[i],a[i+1] = a[i+1], a[i] 
print(a)"""

# Swapping the element in list
"""a = [10, 45,36, 28, 20,16]
a.reverse()
print(a)
left = 0
right = len(a) - 1
while left < right:
    a[left], a[right] = a[right], a[left]
    left += 1
    right -= 1
print(a)"""


# Liear search and binary search in list
"""a = [10, 45,36, 28, 20,16]
search = int(input())
for i in range(len(a)):
    if a[i] == search:
        print(f"{search} is found at index {i}")
        break
else:    
    print(f"{search} is not found in the list")"""
    
"""a = [10, 45,36, 28, 20,16]
search = int(input())
a.sort()
left = 0
right = len(a) - 1
while left <= right:
    mid = (left + right) // 2
    index = mid
    if a[mid] == search:
        print(f"{search} is found at index {mid}")
        break
    elif a[mid] < search:
        left = mid + 1
    else:
        right = mid - 1
else:
    print(f"{search} is not found in the list")"""
    

"""a = [10, 20, 8, 5, 20, 9]
max = a[0]
max2 = a[0]
idex = 0
idex2 = 0
for i in range(len(a)):
    if a[i] > max:
        max2 = max
        idex2 = idex
        max = a[i]
        idex = i
    elif a[i] > max2:
        max2 = a[i]
        idex2 = i
print(f"largest is {max} at {idex}")
print(f"second largest is {max2} at {idex2}") """

"""s1 = "aabbcc"
s2 = "baccab"
if len(s1) == len(s2):
    d = {}
    for i in s1:
        if i in d.keys():
            d[i] += 1
        else:
            d[i] = 1
    for i in s2:
        if i in d.keys():
            d[i] -= 1
        else:
            print("Sorry extra element found")
    for i in d:
        if d[i] != 0:
            print("Sorry element not found")
            break
    else:
        print("String is same")        
                    
    
else:
    print("Not Same")"""
    
"""d = {'a':15,'b':20,'c':13,'d':8}
maximum = float('-inf')
key = float('-inf')
for i in d:
    if d[i]>maximum:
        maximum = d[i]
        key = i
print(key, maximum)""" 


d= {'a': 15, 'b': 20, 'c': 13, 'd': 8}
d = sorted(d.items(), key=lambda x: x[1], reverse=False)
print(dict(d))



        
