print("SOFTWARE DEVELOPMENT - WEEK 1 EXERCISES")

# 1. Even or Odd
num = 24
if num % 2 == 0:
    print("1. Even number")
else:
    print("1. Odd number")

# 2. Largest of three numbers
a, b, c = 10, 25, 15
print("2. Largest:", max(a, b, c))

# 3. Multiplication table
print("3. Multiplication Table")
for i in range(1, 11):
    print(5, "x", i, "=", 5 * i)

# 4. Sum of first 10 numbers
total = 0
for i in range(1, 11):
    total += i
print("4. Sum:", total)

# 5. Factorial
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("5. Factorial:", fact)