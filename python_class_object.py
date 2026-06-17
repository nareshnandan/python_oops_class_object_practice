# ==========================================================
# OOP Practice Questions (Class, Object, __init__, self)
# Level: Basic to Moderate
# Total Questions: 20
# ==========================================================

# ==========================================================
# Question 1:
# Create a class Student.
# Use __init__ to store name.
# Create an object and print the name.
# ==========================================================

class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Ravi")

print(s1.name)

# Explanation:
# self.name stores the value passed to name.
# s1.name accesses the stored value.


# ==========================================================
# Question 2:
# Create a class Employee.
# Store employee name and company name.
# Print both values.
# ==========================================================

class Employee:
    def __init__(self, name, company):
        self.name = name
        self.company = company

e1 = Employee("Rahul", "Infosys")

print(e1.name)
print(e1.company)

# Explanation:
# Multiple values can be stored using __init__.


# ==========================================================
# Question 3:
# Create a class Car.
# Store brand name.
# Print brand.
# ==========================================================

class Car:
    def __init__(self, brand):
        self.brand = brand

c1 = Car("Toyota")

print(c1.brand)

# Explanation:
# Object c1 stores brand inside self.brand.


# ==========================================================
# Question 4:
# Create a class Mobile.
# Store mobile name and price.
# Print both values.
# ==========================================================

class Mobile:
    def __init__(self, name, price):
        self.name = name
        self.price = price

m1 = Mobile("Samsung", 25000)

print(m1.name)
print(m1.price)

# Explanation:
# __init__ runs automatically when object is created.


# ==========================================================
# Question 5:
# Create a class Book.
# Store title.
# Print title.
# ==========================================================

class Book:
    def __init__(self, title):
        self.title = title

b1 = Book("Python Basics")

print(b1.title)

# Explanation:
# title is stored inside self.title.


# ==========================================================
# Question 6:
# Create a class Laptop.
# Store brand and RAM.
# Print both.
# ==========================================================

class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

l1 = Laptop("HP", "8GB")

print(l1.brand)
print(l1.ram)

# Explanation:
# self allows every object to have its own data.


# ==========================================================
# Question 7:
# Create a class Dog.
# Store dog name.
# Create 2 objects and print names.
# ==========================================================

class Dog:
    def __init__(self, name):
        self.name = name

d1 = Dog("Tommy")
d2 = Dog("Rocky")

print(d1.name)
print(d2.name)

# Explanation:
# Each object stores separate values.


# ==========================================================
# Question 8:
# Create a class Movie.
# Store movie name and year.
# Print both.
# ==========================================================

class Movie:
    def __init__(self, name, year):
        self.name = name
        self.year = year

m1 = Movie("KGF", 2022)

print(m1.name)
print(m1.year)

# Explanation:
# Multiple attributes can be stored in one object.


# ==========================================================
# Question 9:
# Create a class Bike.
# Store bike name.
# Print using object.
# ==========================================================

class Bike:
    def __init__(self, name):
        self.name = name

b1 = Bike("Pulsar")

print(b1.name)

# Explanation:
# Data is accessed using object.attribute.


# ==========================================================
# Question 10:
# Create a class Fruit.
# Store fruit name and color.
# Print both.
# ==========================================================

class Fruit:
    def __init__(self, name, color):
        self.name = name
        self.color = color

f1 = Fruit("Apple", "Red")

print(f1.name)
print(f1.color)

# Explanation:
# Attributes are variables belonging to an object.


# ==========================================================
# Question 11:
# Create a class Person.
# Store name and age.
# Print both.
# ==========================================================

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Ramesh", 25)

print(p1.name)
print(p1.age)

# Explanation:
# __init__ initializes object data.


# ==========================================================
# Question 12:
# Create a class City.
# Store city name and state.
# Print both.
# ==========================================================

class City:
    def __init__(self, city, state):
        self.city = city
        self.state = state

c1 = City("Hyderabad", "Telangana")

print(c1.city)
print(c1.state)

# Explanation:
# self.city and self.state belong to the object.


# ==========================================================
# Question 13:
# Create a class BankAccount.
# Store account holder name and balance.
# Print both.
# ==========================================================

class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

a1 = BankAccount("Kiran", 5000)

print(a1.holder)
print(a1.balance)

# Explanation:
# Constructor stores values during object creation.


# ==========================================================
# Question 14:
# Create a class Product.
# Store product name and price.
# Create 2 objects and print values.
# ==========================================================

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

p1 = Product("Mouse", 500)
p2 = Product("Keyboard", 1200)

print(p1.name, p1.price)
print(p2.name, p2.price)

# Explanation:
# Every object keeps its own data separately.


# ==========================================================
# Question 15:
# Create a class School.
# Store school name and location.
# Print both.
# ==========================================================

class School:
    def __init__(self, name, location):
        self.name = name
        self.location = location

s1 = School("ABC School", "Anantapur")

print(s1.name)
print(s1.location)

# Explanation:
# self refers to the current object.


# ==========================================================
# Question 16:
# Create a class Player.
# Store player name and score.
# Print both.
# ==========================================================

class Player:
    def __init__(self, name, score):
        self.name = name
        self.score = score

p1 = Player("Virat", 100)

print(p1.name)
print(p1.score)

# Explanation:
# Object variables are called attributes.


# ==========================================================
# Question 17:
# Create a class Teacher.
# Store teacher name and subject.
# Print both.
# ==========================================================

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

t1 = Teacher("Priya", "Maths")

print(t1.name)
print(t1.subject)

# Explanation:
# Constructor automatically runs when object is created.


# ==========================================================
# Question 18:
# Create a class Rectangle.
# Store length and width.
# Print both values.
# ==========================================================

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

r1 = Rectangle(10, 5)

print(r1.length)
print(r1.width)

# Explanation:
# Values are stored using self.length and self.width.


# ==========================================================
# Question 19:
# Create a class Exam.
# Store subject and marks.
# Create 2 objects and print details.
# ==========================================================

class Exam:
    def __init__(self, subject, marks):
        self.subject = subject
        self.marks = marks

e1 = Exam("Python", 90)
e2 = Exam("Java", 85)

print(e1.subject, e1.marks)
print(e2.subject, e2.marks)

# Explanation:
# Different objects can have different values.


# ==========================================================
# Question 20:
# Create a class Customer.
# Store customer name, city and mobile number.
# Print all details.
# ==========================================================

class Customer:
    def __init__(self, name, city, mobile):
        self.name = name
        self.city = city
        self.mobile = mobile

c1 = Customer("Arun", "Bangalore", 9876543210)

print(c1.name)
print(c1.city)
print(c1.mobile)

# Explanation:
# __init__ is used to initialize object attributes.
# self stores values inside the current object.