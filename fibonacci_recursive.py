def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

num = int(input("Enter a number: "))
output = ""

for i in range(num + 1):
    ans = fibonacci(i)
    if i == 0:
        output = str(ans)
    else:
        output = output + ", " + str(ans)

print(output)
