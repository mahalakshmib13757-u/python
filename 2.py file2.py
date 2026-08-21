

NAME:MAHALAKSHMI B   USN:KUB24EEE015 DATE:21-8-2026

'''
numbenrs = [10,3,5,6,7,8,9,24,3,5,6,7,89]
even=[]
for n in numbers:
    if n % 2 == 0:
        even.append(n)
print(even)
'''
        
        
'''   
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
average = sum(numbers)
print("average:",average)
'''
'''
numbers = [10, 3, 5, 6, 7, 8, 24, 3, 5, 6, 89]

unique_numbers = sorted(set(numbers))

second_smallest = unique_numbers[1]

print("Second smallest number:", second_smallest)
'''
'''
umbers = [-1, 3, 34, -8, -9, 1]

smallest = min(numbers)

print("Smallest number:", smallest)
'''
'''
list1 = [1, 2, 3, 4]
list3 = [4, 3, 5, 6]
list2 = [5, 6, 7, 8]

new_list = list1 + list2 + list3

print(new_list)
'''

'''
num = [3,10,12,54,75,89,25,23]
list = []
for n in num:
    if n % 3!= 0:
        list.append(n)
print(list)

'''
'''     
numbers = [3, 10, 12, 54, 75, 89, 25, 23]

for num in numbers:
    if num % 3 != 0:
        print(num)
'''
'''
numbers = [-1, 3, 34, -8, -9, 1]

numbers[0], numbers[-1] = numbers[-1], numbers[0]

print(numbers)
'''
'''
list1 = [1, 2, 3, 4]
list3 = [4, 3, 5, 6]

common = []

for num in list1:
    if num in list3:
        common.append(num)

print("Repeating values:", common)
'''
'''
string = "universitty"

for char in set(string):
    print(char, ":", string.count(char))
'''
'''
numbers = [3, 10, 15, 54, 75, 89, 25, 23]
list2 = []
for num in numbers:
    if num % 3 == 0:
        if num % 5 ==0:
            list2.append(num) 
print(list2)
'''
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
smallest = min(numbers)
largest = max(numbers)
print("smallest_numbners:",smallest)
print("largest_number:",largest)
'''
'''
numbers = [-1, 3, 34, -8, -9, 1]

numbers[0], numbers[2] = numbers[2], numbers[0]
print(numbers)
'''
'''
list1 = [1, 2, 3, 4]
list3 = [4, 3, 5, 6]

common = []

for num in list1:
    if num in list3:
        common.append(num)

print(" Non repeating values:", common)
'''

num = int(input("Enter a number: "))

if num % 3 == 0:
    square = num ** 2
    print("Square:", square)
else:
    print("Number is not divisible by 3")



