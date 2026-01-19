import random

n = random.randint(1, 10)
print("Random number:", n)

result = 1
output_string = ""

for i in range(n, 0, -1):
    result = result * i
    if i == n:
        output_string = str(i)
    else:
        output_string = output_string + " * " + str(i)

print(str(n) + "! = " + output_string + " = " + str(result))
