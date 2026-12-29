# The while Loop

#example 1
# i = 1
# while i < 6:
#   print(i)
#   i += 1
#example 2

# i = 1
# while i < 6:
#   print(i)
#   if i == 3:
#     break
#   i += 1
#example 3

# i = 1
# while i < 6:
#   print(i)
#   i += 1
# else:
#   print("i is no longer less than 6")

# practice
# Inside the editor, complete the following steps:
# Create a variable i with the value 0
# Write a while loop that runs as long as i is less than 6
# Inside the loop: increment i by 1
# If i equals 3, use continue to skip that iteration
# Print i

i = 1
while i < 6 :
  i+= 1
  if i == 3:
    continue
  print(i)