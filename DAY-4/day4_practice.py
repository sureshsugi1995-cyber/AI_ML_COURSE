# shoping card excersise 

# item_name = input("what is the name of the item: ")
# item_price = int(input("what is the price of the item"))
# quantity = int(input("how many quantity you need"))
# membership_status = input("Enter status (YES or NO): ").strip().upper()

# discount = quantity > 5
# print(discount)
# if item_price <= 0:
#    print("price must be grater then 0")
# if quantity <=0:
#    print("quantity must be grater than 0")
# if discount:
#    print("you are eligible for discount")
# else:
#    print("you are not eligible for discount")

# excersise 2

# Example 1: Ticket validation
# name = input("Enter name: ").strip()
# age = int(input("Enter age: "))
# status = input("Enter status (ACTIVE or INACTIVE): ").strip().upper()

# empty_name = name == ""
# underage = age < 18
# invalid_status = status not in ["ACTIVE", "INACTIVE"]
# print (invalid_status)

# if empty_name:
#     print("Error: Name cannot be empty")

# if underage:
#     print("Warning: User is under 18")

# if invalid_status:
#     print("Error: Invalid status")

# if not (empty_name or underage or invalid_status):
#     print("All details are valid")


# Example 3: Movie ticket calculator
ticket_price = int(input("Ticket price: "))
quantity = int(input("Number of tickets: "))
total = ticket_price * quantity

discount_available = quantity >= 5
senior_customer = input("Are you a senior citizen? (yes/no): ").lower() == "yes"

if discount_available or senior_customer:
    print("You qualify for a discount")
else:
    print("No discount available")

print("Total cost:", total)