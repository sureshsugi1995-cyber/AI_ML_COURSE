# Example 1
# marks = int(input("Enter marks of the student: "))

# if marks >= 90:
#    grade = "A"
# elif marks >= 80:
#    grade = "B"
# elif marks >= 70:
#    grade = "C"
# elif marks >= 60:
#    grade = "D"
# else:
#    grade = "fail"

# print("grade :", grade)

# example 2

# age = int(input("Enter age: "))
# is_student = input("Are you a student? (yes/no): ").lower() == "yes"

# if age < 5:
#     print("Ticket is free")
# elif age >= 60:
#     print("Senior citizen ticket: 100")
# elif is_student:
#     print("Student ticket: 150")
# else:
#     print("Regular ticket: 250")

# example 3

# temperature = int(input("Enter temperature: "))
# weather = input("Enter weather (sunny/rainy/cloudy): ").lower()

# Write your if, elif, and else conditions here

# if temperature < 10:
#    print("wear a heavy jacket")
# elif temperature < 20:
#    print("wear a sweater")
# elif (temperature >= 20 and weather == "sunny"):
#     print("Wear light clothes and sunglasses")
# elif weather == "rainy":
#    print("carry an umberlla")
# else:
#    print("wear comfortable clothes")

# Example : Shipping Cost Calculator

order_total = float(input("Enter order total: "))
member = input("Are you a member? (yes/no): ").strip().lower()

# Add your if / elif / else logic here

if order_total >= 2000:
    shipping_cost = 0
elif member == "yes":
    shipping_cost = 50
else:
    shipping_cost = 100

final_total = order_total + shipping_cost

print(f"Shipping cost: ₹{shipping_cost}")
print(f"Final total: ₹{final_total:.2f}")