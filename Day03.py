# age = 20

# if age >= 18:
#     print("You are eligible for vote.")
# else:
#     print("You are not eligible for vote.")

# marks = 101

# if marks >= 90 and marks <= 100:
#     print("grade: A+")
# elif marks >= 80 and marks < 90 :
#     print("grade A")
# elif marks < 80 and marks >= 70:
#     print("grade B+")
# elif marks < 70 and marks >= 50:
#     print("grade B")
# elif marks < 50 and marks >= 33:
#     print("grade c")
# elif marks < 0 or marks > 100:
#     print("Invalid marks")
# else: 
#     print("fail")

# age = 17

# result = "adult" if age >= 18 else "minor"

# print(result)

# for i in range(1, 6):
#     print(i)

# for i in range(11, 1, -2):
#     print(i)

# i = 1
# while i<=6:
#     if i==5:
#         break
#     print(i)
#     i += 1

# for i in range(1, 6):
#     if i==3:
#         continue
#     print(i)

# names = ["lokesh", "Lucky", "Lakshya"]

# for name in names:
#     print(name)

# for i in range(1, 21):
#     print(i)

# for i in range(1, 50):
#     if(i % 2 == 0):
#         print(i)

# sum = 0
# for i in range(1, 101):
#     sum = sum + i
# print(sum)

# number = int(input("Enter a number"))

# for i in range(1, 11):
#     multiplication = number * i
#     print(number , "*", i , "=" , multiplication)

n = int(input("Enter a number"))
reverse = 0
while n != 0:
    num = n % 10 
    reverse = reverse * 10 + num
    n = n // 10

print(reverse)