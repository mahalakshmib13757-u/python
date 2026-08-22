
NAME : MAHALAKSHMI B , USN :KUB24EEE015 , DATE : 22-8-2026


'''        
#print num divisible by 3,5,8 if none print none
numbers = [3, 10, 15, 54, 75, 25, 23]
list2 = []

for n in numbers:
    if n % 2 == 0 and n % 5 == 0 and n % 8 == 0:
        list2.append(n)

if not list2:
    print("none")
else:
    print(list2)
'''
'''
#find the smallest and largest elements and swap them
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
smallest = min(numbers)
largest = max(numbers)
print("smallest_numbers:",smallest)
print("largest_numbers:",largest)       
'''
'''
#[-1,3,34,-8,-9,1] replce -1 by 100
numbers = [-1, 3, 34, -8, -9, 1]

for i in range(len(numbers)):
    if numbers[i] == -1:
        numbers[i] = 100
print(numbers)
'''

'''
#find the average of 2 list
num1 = [1, 2, 3, 4]
num2 = [3, 4, 5, 6]

average = (sum(num1) + sum(num2)) 

print(average)
'''
'''
#take the number as input and add 5 it if it is divisible by 3
n = int (input("Enter numbers: "))

if n % 3 == 0:
        n = n + 5
print(n)
'''


#take the number as input and add 5 it if it is divisible by 3
'''
n = int (input("Enter numbers: "))

if n % 3 == 0:
        n = n * 5
print(n)
'''
'''
numbers = [3,10,15,54,75,25,23]
for  n in numbers:
    if n %3 == 0:
        if n %5 != 0:
            print(n)
'''
'''
#print only negative numbers
numbers = [-1,3,34,-8,-9,1]
for n in numbers:
    if n < 0:
        print(n)
'''
'''

#greater then 20
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
for n in numbers:
    if n > 20:
        print(n)
'''
'''
#find the count of list
numbers = [1,2,3,4,5,6,7,8,9]
print(len(numbers))
'''

#take 2 num as input from user and check wheter the sum is divisible by 5
'''
num1 =  int(input("Enetr a number"))
num2 = int(input("Enetr a number"))
sum = num1 + num2
if sum % 5 == 0:
    print("sum is divisible by 5")
else:
    print("sum is not divisible by 5")
'''
#find prime numbers
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
for n in numbers:
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                break
        else:
            print(n)
'''
'''
#perform list operation
numbers = [-1,3,34,-8,-9,1]
print("Append:",numbers)
numbers.append(5)
print("Remove:",numbers)
numbers.remove(-8)
print("Sort:",numbers)
numbers.sort()
print("Reverse",numbers)
numbers.reverse()
'''

'''
#find average number
num = [1,2,3,4,5,6,7,8,9]
average = sum(num)
print("Average =",average)
'''
#take the divisor from 1 to10 and check 1578693 is divisible or not if divisible creat a list of divisors that divide it
'''
number = 1578693
divisors = []

for i in range(1, 11):
    if number % i == 0:
        divisors.append(i)

print(divisors)
'''
# take 2 num as input from user and if it divisible by 5 square the number
'''
num1 =  int(input("Enetr a number"))
num2 = int(input("Enetr a number"))
sum = num1 ** num2
if sum % 5 == 0:
    print("sum is divisible by 5")
else:
    print("sum is not divisible by 5")
'''
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
list2 = []
prime = 0
even = 0
odd = 0

for n in numbers:

    
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                break
        else:
            print("Prime:", n)
            prime += n

    
    if n % 2 == 0:
        even += n
        odd += n

print(" prime numbers:", prime)
print(" even numbers:", even)
print("odd numbers:",odd)
print(list2)
'''
'''
numbers = [-1,3,34,-8,-9,1]
for n in numbers:
    if n <=0:
       
            print(" negative number:",n)
'''
'''

#find the average sum count of list
num = [1, 2, 3, 4, 5, 6, 7, 8, 9]

sum_num = sum(num)
count_num = len(num)
average = sum_num / count_num

print("Sum =", sum_num)
print("Count =", count_num)
print("Average =", average)
'''
'''
n = 1578693
for i in range(1, 11):
    if n % i == 0:
         n -= 100
         print(n)
'''
#university count vowels in it
'''
word = "university"

vowels = "aeiou"
count = 0

for char in word:
    if char in vowels:
        count += 1

print("Number of vowels:", count)
'''
#print 89 using index and add 59 to the list in 9th index
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
print(numbers[8])
numbers.insert(9,89)
print(numbers)
'''
#suare elements of the list
'''
numbers = [-1,3,34,-8,-9,1]

squares = []

for num in numbers:
    squares.append(num * num)

print(squares)
'''
# take 2 number as input and 2 floor division
'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = a // b

print("Floor division:", result)
'''         
#find unique number    
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89,7,8,54,621,57,3,5,6,4]

unique = list(set(numbers))

print("Unique numbers:", unique)
    
        
       