# a = 5
# b = 3
# print(a+b)
# print(a*b)
# print(a-b)
# print(a/b)
# print(a//b)
# print(2**3)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# print("Addition", a+b)
# print("subtraction", b-a)
# print("Multiplication", a*b)
# print("Division", a/b)
# print("Floor-Division", a/b)
# print("Power", a**b)
# print("Modulus", a%b)

# a = 20
# b = 10

# print(a==b)
# print(a!=b)
# print(a<b)
# print(a>b)
# print(a>=b)
# print(a<=b)

# x=15
# print(10<x<20)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# print(a==b)
# print(a>b)
# print(a<b)
# print(a!=b)

# age = 20
# has_id = True
# print(age>=18 and has_id)

# a = 10
# b = 5
# print(a > 20 or b < 10)

# is_student = False
# print(not is_student)

age = int(input("Enter your age: "))
has_degree = input("Do you have Degree (yes/no): ").lower() == "yes"
has_skills = input("Do you have Skills (yes/no): ").lower() == "yes"

print(age>=18 and has_degree)
print(has_degree or has_skills)
print(not has_degree)