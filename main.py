#A ridiculously brief introduction to Python
#Python is increasing in popularity, particularly among data scientists.
import this

#Basic Arithmetic in Python 3
#Python is a dynamically typed language. Type checking is done as the code runs and so you do not need to declare variable type

# addition/subtraction
x = 11
y = 5
Addition = x + y
print(Addition)

Subtraction = x - y
print(Subtraction)

# Multiplication
Multiplication = x * y
print(Multiplication)
# Raising to powers (exponentiating)
Exponent = y ** 2
print (Exponent)
# Regular division
Division = x / y
print (Division)
# Integer division
Integer_Division = x // y
print (Integer_Division)
# Modulus - the remainder when x is divided by y
Division_Reminder = x % y
print(Division_Reminder)


#Some mathematical functions

import math
PI = math.pi
print(PI)
Sine = math.sin(1)
print(Sine)

from math import pi
PI_1 = pi
print(PI_1)
Exponent_1 = math.exp(1)
print(Exponent_1)
Log_Exponent = math.log(math.exp(1))
print(Log_Exponent)
Log = math.log(25,5)
print(Log)

#Fun with strings!

string1 = 'What a nice day!'
string2 = 'Im hungry'

string3 = "What's for dinner?"

# String concatenation

String1_2 =string1+string3
print(String1_2)

String1_Space_2 = string1 + ' ' + string3
print(String1_Space_2)
# Indexing a string

print(string1[1:5])

print(string1[1:4])

today = '12Jul2021'
day = today[0:2]  # python is 0-based
month = today[2:5]
year = today[5:]

print(day)

print(day,month,year)

tomorrow = int(day) + 1

print(tomorrow,month,year)

#This is a test of f string in python
print(f"{string1} {string3} {string2}. This is a nice example, and data is {day} {month} {year}")

#Lists
#Lists are the most basic form of array-like object in Python. It's fairly natural to use a list like a stack (Last-in, First-out).
#You don't need to import any special functionalities, you can simply append the the end of the list and pop from the end of the list.
# It is possible to treat a list like a queue (First-in, First-out).
# You can specify where you'd like to insert a new element with the insert method.
# And you can use list.pop([i]) to "pop" an element residing at index i from the list.
# However, you should keep in mind that inserting elements near the beginning of a list is slow.
# That's because when you insert a new element at the beginning, you need to shift all of the other elements over by one.
# For that reason, you may want to use the deque functionality from collections.
# Deque stands for double-ended queue; it was written to allow for fast pops and appends from both the end and the beginning of a list.

# we can store whatever we want in lists!
x = [2,1,5,'the kitchen sink', 3.14, math.pi, []]
print(x)
# remember, Python indexing starts at 0
print(x[0])

# and array/list slicing in Python ending index in EXCLUSIVE,
# but the beginning index is INCLUSIVE
print(x[1:3])

# you can even reference elements from the end of the list!
print(x[-1])
print(x[-2])
print(x[-2:])

# Appending to a list:
x.append(5)
print(x)

# Remove last element from a list:
last_val = x.pop(3)
print(x)
last_val
x.pop()

print(x)
x.remove(2)
print(x)

# list.insert(i, elem)
x.insert(0,2)
print(x)
print(7 in x)

from collections import deque
queue = deque(x)
print(queue.popleft())

#if/else and logical operators

# Assign the value of 5 to a variable called x
x = 5

# Set up a conditional to test the parity of x
if x//2 == x/2:
    print('x is even!')
else:
    print('x is odd!')

# If a condition is "NOT False", it will be executed.
if x:
    print('x is Not False')
else:
    print('x is a liar"')

# You can switch back and forth between using True and False or the respective integers 1 and 0

if True == 0:
    print("Hmm, that seems strange")
else:
    print("All is well")

print(True + False)

# Syntax for else and else if clauses
# Python will check each block in succession and executes the first
# one that it finds to be true.
# If none of these are true and an else clause is defined, then python
# will execute the lines within the else block.
# If no else block is specified, then python will not execute any
# of the expressions.

y = 87

if y < 10:
    print("Please see me in my office.")

elif 10 <= y < 50:
    print("You need to spend significantly more time studying.")

elif 50 <= y < 70:
    print("I suggest looking for a private tutor.")

elif 70 <= y < 85:
    print("Solid work.")

elif 85 <= y < 90:
    print("Nice job!")

else:
    print("Outstanding!")

# This set of consecutive if statements will also provide the same result. All if statements
# will be tested. In the previous example, once a condition is met, the other "elifs" will
# be skipped.

y = 87

if y < 10:
    print("Please see me in my office.")

if 10 <= y < 50:
    print("You need to spend significantly more time studying.")

if 50 <= y < 70:
    print("I suggest looking for a private tutor.")

if 70 <= y < 85:
    print("Solid work.")

if 85 <= y < 90:
    print("Nice job!")

if y >= 90:
    print("Outstanding!")

# We can also compress an if/else code block into one line

in_Colorado = True

print("It's a beautiful life.") if in_Colorado else print("Everything is gray.")

#Loops
#You can loop over indices like you would in C++ or Fortran by using range.
#Note that range(3) makes use of the fact that Python
# is 0-based and will loop over something of length 3: [0, 1, 2]

# Let's start off with a basic for loop
for i in range(3):
    print(i)

print(list(range(3)))

#You can also loop over the elements of a list:

# Demonstrate a for loop that loops over the elements in the given list and prints them to the screen
x = [2, 7, -153, 'octopus']

for i in x:
    print(i)

# Demonstrate the syntax difference in just looping over the indices
for i in range(len(x)):
    print(x[i])

# Investigate the difference between range(5) and range(1,5)
print(list(range(5)))
print(list(range(1,5)))
print(list(range(1 , 11, 2)))

#List Comprehension
#A list comprehension is a very concise way to create a list. Recall lines 5 and 6 from the Zen of Python song:
#Flat is better than nested. Sparse is better than dense.
#Essentially, instead of constructing a several line loop to modify element of a list (or append new elements, or...)
# , we can create in the list in one line!

# For example, consider a for loop to add elements one by one to a list
listOfFive = []
for i in range(5):
    listOfFive.append(i)

print(listOfFive)

# versus a List Comprehension
listcomp1 = [i for i in range(5)]
print(listcomp1)

# Write a list comprehension that contains boolean values. Specifically, have the entry in the list be TRUE
# if the value in listcomp1 is 3 and FALSE otherwise
booleans = [i==3 for i in listcomp1]
print(booleans)

# Report the total number of times that 3 appeared in the list, listcomp1
count = len([elem for elem in listcomp1 if elem == 3])
print(count)

li = [elem for elem in listcomp1 if elem == 3]
print(li)
count = len(li)
print(count)

# Use a list comprehension to generate (x,y) points where the x value is 0, 1, 2, 3, 4 and the y value is 5, 6, 7, 8, 9
points = [(x, y) for x in range(5) for y in range(5,10)]
print(points)
points = []
for x in range(5):
    for y in range(5, 10):
        points.append((x,y))
print(points)

# Modify the above to exclude any points with a y coordinate larger than 8
newpoints = [(x, y) for x in range(5) for y in range(5,10) if y<=8]
print(newpoints)

#Defining functions
# I love numbers, but bigger numbers are nice. So let's write a function to add one to a number.

def plus_one_easy(x):
    """   <-- this initial comment is a docstring. Use the tab-completion to witness its FULL POWERS
    Input:
    x = a number
    Output:
    y = a number that is x+1
    """

    # TODO
    y = x + 1
    return y
plus_one_easy(50)


def plus_one(x):
    """
    Input:
    x = a list
    Output:
    y = a list of same length as x, where each element is one more than the corresponding element of x
    """

    # TODO
    y = x
    return y
plus_one([1, 2 , 3 ,4])
plus_one([23 , 44 , 55 , 10])


#Monte Carlo Simulation - Coin Flips
#Let's practice much of what we just covered above with a Monte Carlo simulation.
#We will begin by simulating a random coin flip.
# To do this, we will use the random.choice function from NumPy.
# You can read more about numpy.random.choice here:
# https://numpy.org/doc/stable/reference/random/generated/numpy.random.choice.html

#We will simulate the possible results of flipping a coin by making a list of two strings,
# "H" and "T" for a result of Heads and Tails respectively.
# Call the numpy.random.choice function to make a random choice from our flip list.
# Unless we specify other probabilities, numpy.random.choice will assign all values in a list equal probabilities.

# Begin by importing the NumPy package
import numpy as np

# Create a list with strings to represent the posible results of a coin flip.
flip = ["H","T"]

# Call the numpy.random.choice function to make a random choice from our `flip` list.
result = np.random.choice(flip)

print(result)
#Alright, now let's simulate 25 flips of a coin.
# We can do this in a couple of ways.
# We could create a for loop and run it 25 times, calling numpy.random.choice each time.
# Or, we can use the size parameter in the random.choice function.

# Simulate 25 flips using a loop
#TODO
flip_25_loop = []
for i in range(25):
    flip_25_loop.append(np.random.choice(flip))
    print(flip_25_loop)


# Simuliate 25 flips using the size parameter in the random.choice function
#TODO
flips_25 = np.random.choice(flip , size = 25)
print(flips_25)

#We can also adjust the probabilities of flipping a Heads versus Tails by adding a probabilities
# parameter as seen in the next cell. This is useful if you are trying to simulate a biased coin.

# Calculate and print the probability of Heads from the list of flips
flips = ['T', 'H', 'H', 'T', 'T', 'T', 'H', 'H', 'H', 'H', 'H', 'T', 'T', 'H', 'H']
#TODO
total_flips = len(flips)
total_Heads = len([head for head in flips if head == 'H'])
probability_Heads = total_Heads / total_flips

# # Calculate and print the probability of Tails from the list of flips
#TODO
print (probability_Heads)

np.random.seed(712)

def coinflipsim(number_of_flips):
    """ This function (coinflipsim) simulates n (num_flips) coin flips and return P(Heads)."""
    # 1. create a list containing the results of num_flips number of random coin flips
    flips_2 = np.random.choice(["H", "T"], size = number_of_flips)
    # 2. sum up the number of heads
    number_of_head = sum(flips_2 == 'H')

    # 3. compute the probability of the coin coming up heads, call this variable prob_heads
    probability_Head = number_of_head / number_of_flips
    # 4. return prob_heads


    return probability_Head

# call the coinflipsim function 100 times with num_flips = 100 each time
runs = [coinflipsim(100) for i in range (100)]
average = sum(runs) / 100
print(average)
# compute the average prob_heads

# Two ways to compute the average result. The first is to use a for loop. The second is to
# use a list comprehension.
