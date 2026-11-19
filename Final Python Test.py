# 1] Write a Python program to reverse a number without converting it into a string.

num = 12345
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse:", reverse)


# 2] Write a program to check whether a number is a palindrome.

num = 121
temp = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if temp == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 3] Write a program to check whether a number is an Armstrong number.

num = 153
temp = num
total = 0
power = len(str(num))

while num > 0:
    digit = num % 10
    total = total + digit ** power
    num = num // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")


# 4] Write a program to find the factorial of a number using a loop.

num = 5
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)


# 5] Write a program to generate the Fibonacci series up to N terms.

n = 10
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c


# 6] Write a program to check whether a number is prime.

num = 7
count = 0

if num > 1:
    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime Number")


# 7] Write a program to print all prime numbers between 1 and 100.

for num in range(2, 101):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print(num, end=" ")


# 8] Write a program to find the GCD and LCM of two numbers.

a = 12
b = 18
x = a
y = b

while b != 0:
    temp = b
    b = a % b
    a = temp

gcd = a
lcm = (x * y) // gcd

print("GCD:", gcd)
print("LCM:", lcm)


# 9] Write a program to reverse a string without using slicing.

text = "python"
reverse = ""

for ch in text:
    reverse = ch + reverse

print("Reverse:", reverse)


# 10] Write a program to check whether a string is a palindrome.

text = "madam"
reverse = ""

for ch in text:
    reverse = ch + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 11] Write a program to count vowels, consonants, digits and special characters in a string.

text = "Hello123@"
vowels = 0
consonants = 0
digits = 0
special = 0

for ch in text:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels = vowels + 1
        else:
            consonants = consonants + 1
    elif ch.isdigit():
        digits = digits + 1
    else:
        special = special + 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Special Characters:", special)


# 12] Write a program to find the frequency of each character in a string.

text = "hello"
frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] = frequency[ch] + 1
    else:
        frequency[ch] = 1

print(frequency)


# 13] Write a program to find the first non-repeating character in a string.

text = "aabbcde"

for ch in text:
    if text.count(ch) == 1:
        print("First non-repeating character:", ch)
        break
else:
    print("No non-repeating character found")


# 14] Write a program to remove duplicate characters from a string.

text = "programming"
result = ""

for ch in text:
    if ch not in result:
        result = result + ch

print(result)


# 15] Write a program to check whether two strings are anagrams.

str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("Anagram")
else:
    print("Not Anagram")


# 16] Write a program to find the longest word in a sentence.

text = "Python is a very powerful programming language"
words = text.split()
longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)


# 17] Find the second-largest element in a list without using sort().

arr = [10, 20, 30, 40, 40]
largest = float('-inf')
second = float('-inf')

for num in arr:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

if second == float('-inf'):
    print("Second largest not found")
else:
    print("Second largest:", second)


# 18] Remove duplicate elements from a list without using set().

arr = [1, 2, 2, 3, 4, 4, 5]
result = []

for num in arr:
    if num not in result:
        result.append(num)

print(result)


# 19] Find the common elements between two lists.

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Common elements:", common)


# 20] Move all zeros to the end of a list without changing the order of other elements.

arr = [0, 1, 0, 3, 12]
result = []

for num in arr:
    if num != 0:
        result.append(num)

zero_count = len(arr) - len(result)

for i in range(zero_count):
    result.append(0)

print(result)


# 21] Find the missing number in a list containing numbers from 1 to N.

arr = [1, 2, 3, 5, 6]
n = 6

total = n * (n + 1) // 2
actual = sum(arr)
missing = total - actual

print("Missing number:", missing)


# 22] Find the maximum difference between two elements where the larger element appears after the smaller element.

arr = [2, 3, 10, 6, 4, 8]
minimum = arr[0]
max_diff = arr[1] - arr[0]

for i in range(1, len(arr)):
    difference = arr[i] - minimum

    if difference > max_diff:
        max_diff = difference

    if arr[i] < minimum:
        minimum = arr[i]

print("Maximum difference:", max_diff)


# 23] Rotate a list to the right by K positions.

arr = [1, 2, 3, 4, 5]
k = 2
k = k % len(arr)

result = arr[-k:] + arr[:-k]

print(result)


# 24] Find all pairs in a list whose sum equals a given target.

arr = [2, 4, 3, 5, 7, 8]
target = 7

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            print(arr[i], arr[j])


# 25] Write a program to count the frequency of each word in a paragraph.

text = "python is easy and python is powerful"
words = text.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] = frequency[word] + 1
    else:
        frequency[word] = 1

print(frequency)


# 26] Write a program to merge two dictionaries. If a key exists in both, add their values.

dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 5, 'c': 10, 'd': 40}
result = dict1.copy()

for key in dict2:
    if key in result:
        result[key] = result[key] + dict2[key]
    else:
        result[key] = dict2[key]

print(result)


# 27] Write a program to sort a dictionary based on its values.

data = {'a': 30, 'b': 10, 'c': 20}
result = dict(sorted(data.items(), key=lambda x: x[1]))

print(result)


# 28] Given a list of student dictionaries containing name and marks, find the student with the highest marks.

students = [
    {'name': 'Rahul', 'marks': 85},
    {'name': 'Amit', 'marks': 95},
    {'name': 'Priya', 'marks': 90}
]

highest = students[0]

for student in students:
    if student['marks'] > highest['marks']:
        highest = student

print("Topper:", highest['name'])
print("Marks:", highest['marks'])


# 29] Group words from a list based on their first character using a dictionary.

words = ["apple", "ant", "banana", "ball", "cat", "car"]
result = {}

for word in words:
    first = word[0]

    if first in result:
        result[first].append(word)
    else:
        result[first] = [word]

print(result)


# 30] Convert two lists into a dictionary, where the first list contains keys and the second contains values.

keys = ['name', 'age', 'city']
values = ['Rahul', 22, 'Pune']
result = {}

for i in range(len(keys)):
    result[keys[i]] = values[i]

print(result)


# 31] Write a recursive function to calculate the factorial of a number.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


print(factorial(5))


# 32] Write a recursive function to find the sum of digits of a number.

def sum_digits(num):
    if num == 0:
        return 0
    else:
        return (num % 10) + sum_digits(num // 10)


print(sum_digits(1234))


# 33] Implement your own map() function without using Python's built-in map().

def my_map(func, values):
    result = []

    for num in values:
        result.append(func(num))

    return result


def square(num):
    return num * num


arr = [1, 2, 3, 4, 5]
print(my_map(square, arr))


# 34] Implement a function that accepts a list and returns a new list containing only even numbers.

def even_numbers(arr):
    result = []

    for num in arr:
        if num % 2 == 0:
            result.append(num)

    return result


arr = [1, 2, 3, 4, 5, 6]
print(even_numbers(arr))


# 35] Write a function to flatten a nested list.

def flatten(arr):
    result = []

    for item in arr:
        if isinstance(item, list):
            result = result + flatten(item)
        else:
            result.append(item)

    return result


arr = [1, [2, 3], [4, [5, 6]]]
print(flatten(arr))


# 36] Student Management System
# Create a console-based application with the following operations:
# - Add student
# - Display all students
# - Search student by ID
# - Update student details
# - Delete student

students = []

def add_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))

    student = {'id': sid, 'name': name, 'age': age}
    students.append(student)
    print("Student Added Successfully")


def display_students():
    if len(students) == 0:
        print("No students found")
    else:
        for student in students:
            print(student)


def search_student():
    sid = int(input("Enter Student ID: "))

    for student in students:
        if student['id'] == sid:
            print(student)
            return

    print("Student Not Found")


def update_student():
    sid = int(input("Enter Student ID: "))

    for student in students:
        if student['id'] == sid:
            student['name'] = input("Enter New Name: ")
            student['age'] = int(input("Enter New Age: "))
            print("Student Updated")
            return

    print("Student Not Found")


def delete_student():
    sid = int(input("Enter Student ID: "))

    for student in students:
        if student['id'] == sid:
            students.remove(student)
            print("Student Deleted")
            return

    print("Student Not Found")


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        print("Thank You")
        break
    else:
        print("Invalid Choice")


# 37] Bank Account Management
# Create a bank account program with:
# - Create account
# - Deposit money
# - Withdraw money
# - Check balance
# - Display account details

account = {}

def create_account():
    account['name'] = input("Enter Name: ")
    account['account_no'] = int(input("Enter Account Number: "))
    account['balance'] = 0
    print("Account Created Successfully")


def deposit():
    amount = int(input("Enter Deposit Amount: "))

    if amount > 0:
        account['balance'] = account['balance'] + amount
        print("Amount Deposited")
    else:
        print("Invalid Amount")


def withdraw():
    amount = int(input("Enter Withdraw Amount: "))

    if amount <= 0:
        print("Invalid Amount")
    elif amount <= account['balance']:
        account['balance'] = account['balance'] - amount
        print("Withdrawal Successful")
    else:
        print("Insufficient Balance")


def check_balance():
    print("Balance:", account['balance'])


def display_details():
    print(account)


while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Account Details")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        create_account()
    elif choice == 2:
        if account:
            deposit()
        else:
            print("Create Account First")
    elif choice == 3:
        if account:
            withdraw()
        else:
            print("Create Account First")
    elif choice == 4:
        if account:
            check_balance()
        else:
            print("Create Account First")
    elif choice == 5:
        if account:
            display_details()
        else:
            print("Create Account First")
    elif choice == 6:
        break
    else:
        print("Invalid Choice")


# 38] Employee Salary Management
# Create a program to:
# - Add employee details
# - Calculate gross salary
# - Calculate deductions
# - Calculate net salary
# - Display employee salary details

employees = []

def add_employee():
    name = input("Enter Employee Name: ")
    emp_id = int(input("Enter Employee ID: "))
    basic = float(input("Enter Basic Salary: "))

    hra = basic * 0.20
    da = basic * 0.10
    gross = basic + hra + da
    deduction = basic * 0.05
    net = gross - deduction

    employee = {
        'name': name,
        'id': emp_id,
        'basic': basic,
        'gross': gross,
        'deduction': deduction,
        'net_salary': net
    }

    employees.append(employee)
    print("Employee Added Successfully")


def display_employees():
    if len(employees) == 0:
        print("No Employees Found")
    else:
        for employee in employees:
            print(employee)


while True:
    print("\n1. Add Employee")
    print("2. Display Salary Details")
    print("3. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_employee()
    elif choice == 2:
        display_employees()
    elif choice == 3:
        break
    else:
        print("Invalid Choice")


# 39] Library Management System
# Create a program to:
# - Add books
# - Display available books
# - Issue a book
# - Return a book
# - Search books by title

books = []

def add_book():
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Book Title: ")

    book = {'id': book_id, 'title': title, 'available': True}
    books.append(book)
    print("Book Added Successfully")


def display_books():
    for book in books:
        if book['available']:
            print(book)


def issue_book():
    book_id = int(input("Enter Book ID: "))

    for book in books:
        if book['id'] == book_id:
            if book['available']:
                book['available'] = False
                print("Book Issued Successfully")
            else:
                print("Book Already Issued")
            return

    print("Book Not Found")


def return_book():
    book_id = int(input("Enter Book ID: "))

    for book in books:
        if book['id'] == book_id:
            if not book['available']:
                book['available'] = True
                print("Book Returned Successfully")
            else:
                print("Book Was Not Issued")
            return

    print("Book Not Found")


def search_book():
    title = input("Enter Book Title: ")

    for book in books:
        if title.lower() in book['title'].lower():
            print(book)
            return

    print("Book Not Found")


while True:
    print("\n1. Add Book")
    print("2. Display Available Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_book()
    elif choice == 2:
        display_books()
    elif choice == 3:
        issue_book()
    elif choice == 4:
        return_book()
    elif choice == 5:
        search_book()
    elif choice == 6:
        break
    else:
        print("Invalid Choice")


# 40] Task Management Application
# Create a console-based task manager with:
# - Add task
# - View all tasks
# - Update task
# - Delete task
# - Mark task as completed
# - Filter completed and pending tasks

tasks = []

def add_task():
    task = input("Enter Task: ")
    data = {'task': task, 'completed': False}
    tasks.append(data)
    print("Task Added")


def view_tasks():
    for i in range(len(tasks)):
        print(i + 1, tasks[i])


def update_task():
    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):
        new_task = input("Enter New Task: ")
        tasks[num - 1]['task'] = new_task
        print("Task Updated")
    else:
        print("Invalid Task Number")


def delete_task():
    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):
        tasks.pop(num - 1)
        print("Task Deleted")
    else:
        print("Invalid Task Number")


def complete_task():
    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):
        tasks[num - 1]['completed'] = True
        print("Task Completed")
    else:
        print("Invalid Task Number")


def filter_tasks():
    print("\nCompleted Tasks:")
    for task in tasks:
        if task['completed']:
            print(task['task'])

    print("\nPending Tasks:")
    for task in tasks:
        if not task['completed']:
            print(task['task'])


while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Completed")
    print("6. Filter Tasks")
    print("7. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_task()
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        update_task()
    elif choice == 4:
        delete_task()
    elif choice == 5:
        complete_task()
    elif choice == 6:
        filter_tasks()
    elif choice == 7:
        break
    else:
        print("Invalid Choice")
