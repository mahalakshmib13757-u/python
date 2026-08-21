      
'''
hall_ticket=True
clg_id=True
if hall_ticket or clg_id:
    print("you are allowed ")
else:
    print("allowed")
'''
 
'''
print((36+3)//(3+10)+(10+2))
'''
'''
print((97+3)//(3+7)+(10+2)*(5-2))
'''
'''
name=input("enter your name:")
if name=="shiva":
    print("Hello,shiva")
else:
    print(Hello,strnger)
'''


'''
age = int(input("Enter your age:"))
has_id = False
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Bring ID")
else:
        print("Not allowed")
'''
'''
numb = [1,2,3,4,5]
for i in range(1,5):
    print(i)
'''
'''
fruits = ["apple","banan","mango","orange"]
print(fruits[0])
print(fruits[2])
'''
'''
name = ['rahul','amit','sumit','ajay','rohan','vishal','anuj']
print(name[0])
print(name[2])
print(name[6])
print( name)
'''

'''
fruits = ["apple","banan","mango","orange"]
print(fruits[-4])
print(fruits[-3])
'''
#number = [10,20,30,40,50]
#print(number[2:3:4])
#print(number[1:4])
'''
names = ["Asha","Ravi"]
names.append("meera")
names.insert(2,"Arun")
print(names)
'''
'''
numbers = [30,10,20]
numbers.reverse()
print(numbers)
'''
'''
#add  2 numbers
a=30
b=470
sum=(a+b)
print(sum)
'''
'''
#creat a list and insert a value
names = ["maha","shiva","lakshmi","kumar"]
names.insert(2,"shiva")
print(names)


#write a program using if else statememt

hall_ticket=True
clg_id=True
if hall_ticket or clg_id:
    print("you are allowed")
else:
    print("allowed")
    '''
'''
names = {"Asha","Ravi","Asha","Meer"}
print(names)
'''

'''
numbers = {10,20,30,20,10}
print(numbers)
empty = set()
'''
'''
numbers = {10,20,30,40,50,50,40,30,20,10}
print(numbers)
empty = set()
'''
'''
student = {
    "name" : "maha",
    "age" : 20,
    "dept" : "EEE",
    "marks" : 7
    }
print(student)
'''
'''
student = {"name":"maha","marks":88}
student["marks"]=80
print(student)
'''
'''
student = {"name":"maha","marks":80}
student["marks"]=80
student["city"] = "Bengaluru"
print(student)
'''
'''
#sum of 3 numbers
A=50
B=40
C=30
sum=A+B+C
print(sum)
'''
'''
#insert 3 value in a list
names = ["maha","shiva","lakshmi","kumar"]
names.insert(3,"kumar")
print(names)
'''

'''
# create a dictionaries having 5 elementes in it
student = {
    "name" : "maha",
    "age" : 20,
    "dept" : "EEE",
    "marks" : 7,
    "city" : "ballari"

    }
print(student)
'''

'''
#create a list and sort it
numbers = [10,20,3]
numbers.sort()
print(numbers)
'''

'''
#create a list and append a value to it
names = ["chiku","chacha","thatha"]
names.append("dudu")
print(names)
'''
'''
class Student:
    student1 = Student()
    student2 = Student()
'''
'''
class Student:
 def __init__(self,name,marks,age):
    self.name = name
    self.marks = marks
    self.age = age
    
student1 = Student("bubu",99,20)
print(student1.name)
print(student1.marks)
print(student1.age)

student2 = Student("dudu",87,25)
print(student2.name)
print(student2.marks)
print(student2.age)

student3 = Student("dudu",77,30)
print(student3.name)
print(student3.marks)
print(student3.age)
'''
'''
class student:
    def attend(self):
        print("maha is attending")
s1 = student()
s1.attend()
'''
'''
class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("Meow")
class kids:
    def sound(self):
     print("Papaa")        
Dog().sound()
Cat().sound()   
kids().sound()
'''
'''
#inheritance

class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Breaking")
dog = Dog()
dog.eat()
dog.bark()
'''
'''
class BankAccount:
     def __init__(self,owner,balance=0):
         self.owner = owner = owner
         self.balance = balance
     def deposit(self,amount):
        self.balance += amount
     def withdraw(self,amount):
        if amount <=self.balance:
            self.balance -= amount
     def show_balance(self):
        print(self.balance)
        
        
account = BankAccount("Asha",1000)
account.deposit(500)
account.withdraw(200)

account.show_balance()
'''
'''
a=35
b=45
choice = input("enter your choice(+,-,*,/):")
if choice == "+":
    print(a+b)
elif choice == "-":
    print(a-b)
elif choice == "*":
    print(a*b)
elif choice == "/":
    print(a/b)
else:
    print("invalid choice")
'''
'''
num = int(input("Enter a number:"))
if num  == 0:
    print("Even")
else:
    print("odd")
'''
'''   
numbers = [10,25,7,40,18]

largest = numbers[0]

for n in numbers:
    if  n > largest:
        largest = n
        
        print(largest)
'''

'''
numbers = [10,25,7,40,18]
 
target = 40
 
for i in range(len(numbers)):
 if numbers[i] == target:
         print("Found at index",i)
         break
'''
'''
numbers = [10,25,7,40,18]
 
target = 40
 
for i in range(len(numbers)):
 if numbers[i] == target:
         print("Found at index",i)
         
 else:
      print("number was  not find")                                                                  
  '''                                                            
                                                                  
'''
numbers = [10,25,7,40,18]
 
target = 40
 
for i in range(len(numbers)):
 if numbers[i] == target:
         print("Found at index",i)
         break
 else:
      print("number was  not find")                                                             
'''
'''
number = [10,20,30,40,50,60,70,80,90]

target = 100
middle = 50
for i in range(len(number)):
    if i < middle:
        if number [i] == target:
         
         print("found at index",i)
    else:
        print("number not found")
'''

'''
student = {
    'name' : 'dudu',
    'age' : 23,
    'dept' : 'mech',
    'city' : 'ballri',
}
print(student)
'''
'''
names = [ 'maha','shiva','kandaa']
names.insert(2,"maha")
print(names)
'''
'''
list = [1,2,3,4,5,6,7,]
list.reverse()
print(list)
'''
'''
num = int(input("Enetr a number"))
if num == 0:
    print("odd") 
else:
    print("even") 
'''
'''
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
numbers = [5,3,4,1]
bubble_sort(numbers) 
print(numbers)   
'''
'''
def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1,len(arr)):
            if arr[j] < arr [min_index]:
                arr[i], arr[min_index] = arr[min_index],arr[i]
numbers = [5,3,4,1]
selection_sort(numbers)
print(numbers)
'''
'''
def insertion_sort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -=1
            arr[j+1] = key
numbers = [5,3,4,1]
insertion_sort(numbers)
print(numbers)
'''
'''
numbers = [1.2,2,2.5,35,0.1]
smallest=numbers[0]
for n in numbers:
    if n < smallest:
        smallest = n
        print(smallest)
'''
'''
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
'''
'''
queue = []
queue.append("maha")
queue.append("shiva")
queue.append("dudu")
person = queue.pop(0)
print(person)
print(queue)    
'''
'''
year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 5 == 0:
    print("leap a year")
else:
    print("not a leap year")
'''
'''
a=float(input("Enter a number"))
b=float(input("Enter a number"))
print("add",a+b)
print("sub",a-b)
print("mult",a*b)
print("divd",a/b)
'''
'''
a =int(input("Enter a first number"))
b=int(input("Enter a second number"))
a, b = b,a
print("after swapping")
print("a",a)
print("b",b)
'''
'''
numbers = [2,3,4,5,6,7]
largest = numbers[0]
second_largest =  numbers [1]
for n in  numbers :
      if n  > largest:
          second_largest = largest
          largest = n
          print(second_largest)
          
          
          year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 5 == 0:
    print("leap a year")
else:
    print("not a leap year")
'''
'''
a=float(input("Enter a number"))
b=float(input("Enter a number"))
print("add",a+b)
print("sub",a-b)
print("mult",a*b)
print("divd",a/b)
'''
'''
a =int(input("Enter a first number"))
b=int(input("Enter a second number"))
a, b = b,a
print("after swapping")
print("a",a)
print("b",b)
'''
'''
numbers = [2,3,4,5,6,7]
largest = numbers[0]
second_largest =  numbers [1]
for n in  numbers :
      if n  > largest:
          second_largest = largest
          largest = n
          print(second_largest)

          
          
       
       year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 5 == 0:
    print("leap a year")
else:
    print("not a leap year")
'''
'''
a=float(input("Enter a number"))
b=float(input("Enter a number"))
print("add",a+b)
print("sub",a-b)
print("mult",a*b)
print("divd",a/b)
'''
'''
a =int(input("Enter a first number"))
b=int(input("Enter a second number"))
a, b = b,a
print("after swapping")
print("a",a)
print("b",b)
'''
'''
numbers = [2,3,4,5,6,7]
largest = numbers[0]
second_largest =  numbers [1]
for n in  numbers :
      if n  > largest:
          second_largest = largest
          largest = n
          print(second_largest)
       year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 5 == 0:
    print("leap a year")
else:
    print("not a leap year")
a=float(input("Enter a number"))
b=float(input("Enter a number"))
print("add",a+b)
print("sub",a-b)
print("mult",a*b)
print("divd",a/b)

a =int(input("Enter a first number"))
b=int(input("Enter a second number"))
a, b = b,a
print("after swapping")
print("a",a)
print("b",b)
'''
'''
numbers = [2,3,4,5,6,7]
largest = numbers[0]
second_largest =  numbers [1]
for n in  numbers :
      if n  > largest:
          second_largest = largest
          largest = n
          print(second_largest)

          
          
       
       year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 5 == 0:
    print("leap a year")
else:
    print("not a leap year")
'''
'''
a=float(input("Enter a number"))
b=float(input("Enter a number"))
print("add",a+b)
print("sub",a-b)
print("mult",a*b)
print("divd",a/b)
'''
'''
a =int(input("Enter a first number"))
b=int(input("Enter a second number"))
a, b = b,a
print("after swapping")
print("a",a)
print("b",b)
'''
'''
n = 5

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
'''
'''
text = input("Enter a string: ")

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character frequencies:", frequency)
'''
'''
class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b



calc= Calculator()


print("Addition:", calc.add(20, 10))
print("Subtraction:", calc.subtract(20, 10))
print("Multiplication:", calc.multiply(20, 10))
print("Division:", calc.divide(20, 10))


print("Division by zero:", calc.divide(20, 0))
'''
'''
year = int(input("Enter a year"))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 4 == 0:
    print("leap a year")
else:
    print("not a leap year")
''' 
''' 
num = [20,30,40,7,17,]
smallest = num[0]                                                      
for n in num:
    if n < smallest:
        smallest = n
        print(smallest)
'''
'''
num = list(range(1,21))
count = 0
for num in num:
    if num %2 == 0:
        count = count + 1
print("List:",num)
print("Number of even numbers:",count)
'''
'''
numbers = list(range(1,21))
numbers.reverse()
print("reverselist:",numbers)'''

'''
num = int(input("Enter a number: "))
divisor = int(input("Enter divisor: "))

if num % divisor == 0:
    print("The number is divisible by the divisor")
else:
    print("The number is not divisible by the divisor")
'''
'''
list = [10,-5,3,-1,7,0,-2,8]

for num in list:
    if num > 0:
        print(num)
'''
'''
list = [10,23,33,40,58,67,72,81,90,100]
divisible = [5]
count = 0
for num in list:
    if num > 0:
        print(num)
'''
'''
numbers = list(range(1,11))
count = 0
for num in numbers:
    if num > 10:
        count += 1
        print("count of numbers greate then 10:",count)
'''

    
'''         
numbers = [100, -5, 32, -100, 750, 0, -2, 81]

sum = 0

for num in numbers:
    if num > 0:
        sum = sum + num

print("Sum of positive numbers =", sum)
'''
'''
numbers = [100,-5,32,-100,750,0,-2,81]
count = 0
for num in numbers:
    if num > 10:
       count = count +1
    print(count)
'''

'''
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

total = 0

for num in numbers:
    total = total + num

average = total / 10

print("Sum =", total)
print("Average =", average)
'''
'''
 odd)
 
'''
'''
numbers = [10, 15, 22, 33, 40, 51, 64, 77, 88, 99]

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even numbers:", even)
print("Odd numbers:",odd)
'''
'''
numbers = [10, 23, 33, 40, 58, 67, 72, 81, 90, 100]

count = 0

for num in numbers:
    if num % 5 == 0:
        count = count + 1

print("Count of numbers divisible by 5 =", count)
''' 
'''
num = [10, -5, -1, 3, 7, 0, -2, 8]

print(num.index(0))
'''
'''
num = [100,-5,32,-100,750,0,-2,81]
print(len(num))              
'''
'''
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
list2 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

list3 = []

for i in range(10):
    list3.append(list1[i] + list2[i])

print("List 1:", list1)
print("List 2:", list2)
print("New List:", list3)

numbers = [10, 15, 22, 33, 40, 51, 64, 75, 80, 91]

even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print("Original list:", numbers)
print("Even numbers:", even_numbers)

'''


'''
numbers= [10,23,33,40,58,67,72,81,90,100]
numbers.insert(7,75)
print(numbers)

'''
'''
list1 = [1,2,3,4,5,6,7,8,9,10]
list2 = [10,20,30,40,50,60,70,80,90,100]
new_list = list1+list2
print(new_list)
   '''
'''  
numbers = [2,23,45,6,87,2,43,56,88,94,]
even = [2,4,6,8,10,12,14,18,32,56]
for i in numbers   
'''
'''
student = {
    'name' : 'dudu',
    'age' : 23,
    'marks' : 88,
    'city' : 'ballari',
}
print(student) 
'''
'''
# take then input from the user and perform sum of 2 numbers

a,b  = input("Enter a number:").split()
a = int(a) 
b = int(b)
print(a +b)
'''

'''
#create a list ND PERFORM INSERT(),APPEND(),REMOVE() OPERTATION ON IT
list = [32,55,68,74,12,32]
list.insert(2,12)
list.append(99)
list.remove(74)
print(list)
'''
'''
student ={"name":"maha","age":45 } 
student['name'] = ('dudu',  'chinnu' , 'bubu' )
student['marks']= ('88','72','32')
student['city']= 'ballari'
print(student)
'''
'''
str1 = "hello,world"
str2 = "who are you"

result = str1  + str2

print(result)
'''
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
           11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Number of even numbers:", even_count)
print("Number of odd numbers:", odd_count)
'''
'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
'''
'''
list1 = [10, 30, 48, 867, 86, 88]
list2 = [48, 86, 78, 45, 885]

for x in list1:
    if x in list2:
        print(x)
'''
'''
list1 = [1,2,3,4]
list2 = [2,2,4,5]
list3 = [1,2,3,4,5]
list4 = []
for a in list1:
    if a in list2:
        if a in list3:
            list4 = a
            print(list4)
'''            
            
            

'''
input_list = [10, 5, 20, 8]

result = sorted(input_list)

print(result)
'''

'''
numbers = [1, 0, 5, 0, 8, 3, 0]

result = []

for num in numbers:
    if num != 0:
        result.append(num)

print(result)
'''




'''
numbers = list(map(int, input("Enter numbers: ").split()))

result = []

for num in numbers:
    if num % 2 == 0 and num % 5 == 0:
        result.append(num)

print("Result:", result)
'''
'''

marks = int(input("Enter student marks: "))

if marks <= 50 :
    print("Poor")
elif marks >= 75:
    print("Good")
else:
    print("Excellent")
'''
'''

numbers = list(map(int, input("Enter numbers: ").split()))

print("Original list:", numbers)


numbers.append(100)
print("After append:", numbers)

numbers.remove(100)
print("After remove:", numbers)

numbers.sort()
print("Sorted list:", numbers)

numbers.reverse()
print("Reversed list:", numbers)
'''

'''
numbers = [1,2,3,4,5,6,78,9,10,22]
for i in numbers:
    if i %2:
        print(i,"even")
    else:
        print(i,"odd")
    
numbers = list(map(int, input("Enter numbers: ").split()))
even = []
for num in numbers:
    if num % 2 == 0:
        even.append(num)
print(even)
'''
'''
numbers = [1,2,3,4,5,6,7,8,9,10]
even = []
odd = []
for n in numbers:
    if n % 2:
        even.append(n)
    else:
        odd.append(n)
        print(even)
        print(odd)
 '''