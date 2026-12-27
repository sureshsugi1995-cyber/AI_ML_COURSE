#for loop
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   print(x)
#   print(type(fruits))

#Looping Through a String

# fruits = ("apple","bannana")
# print(type(fruits))  # <class 'tuple'>

# for x in fruits:
#     print(x)         # apple
#     print(type(x))   

# The break Statement
# break immediately stops the loop when Python reaches it.

# fruits = ["apple", "banana", "cherry", "sugi", "suresh", "harish"]
# for x in fruits:
#   print(x)
#   if x == "suresh":
#     break

# example 2  

# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     break
#   print(x)

# example 3
# continue is a loop statement (not a function). It skips the rest of the current loop iteration and moves to the next one


# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     continue
#   print(x)

# The range() Function
#The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.

# for x in range(8):
#    print(x)

# example 2
#The range() function defaults to 0 as a starting value, however it is possible to specify the starting value by adding a parameter: range(2, 6), which means values from 2 to 6 (but not including 6):
# for x in range(2, 6):
#    if x == 4:
#       break
#    print(x) 

# example 3
# for x in range(2, 6):
#    if x == 4:
#       continue
#    print(x)  
#--------------------------------------------------------------
# example 4
#Increment the sequence with 3 (default is 1):
#range(start,stop,step)
#start is included
#stop is excluded
#step determines the increment
# for x in range(2, 30, 3):
#   print(x)
#--------------------------------------------------------------------
#example 5
# Else in For Loop
#Note: The else block will NOT be executed if the loop is stopped by a break statement.
# for x in range(6):
#   print(x)
# else:
#   print("Finally finished!")
#----------------------------------------------------------------------
# example 6
#Break the loop when x is 3, and see what happens with the else block:
# for x in range(6):
#    if x == 4: break
#    print(x)
# else:
#    print("finnally finished!")
#-------------------------------------------------------------------------------
#example 7
# items = ["pattern", "social", "school", "target", "science"]
# for item in items:
   
#    if item == "maths":
#       print("found")
#       break
# else:
#    print("not found")
#-----------------------------------------------------------------------------
#example 7(nested loop)
#The "inner loop" will be executed one time for each iteration of the "outer loop":
# adj = ["red", "big", "tasty"]
# fruits = ["apple", "banana", "cherry"]

# for x in adj:
#   for y in fruits:
#     print(x, y)
#-----------------------------------------------------------------------------------
#example 8 
#for loops cannot be empty, but if you for some reason have a for loop with no content, put in the pass statement to avoid getting an error.

# for x in [0, 1, 2]:
#   pass

#----------------------------------------------------------------------------------------
#practice 
# Inside the editor, complete the following steps:
# Create a list called fruits with: "apple", "banana", "cherry"
# Write a for loop that prints each item in fruits
# Use break to stop the loop when the item is "banana"
fruits = ["apple", "banana", "cherry"]

for x in fruits:
   print(x)
   if x == "banana":
      break
   