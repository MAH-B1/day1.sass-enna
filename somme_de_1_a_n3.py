n = int(input("Enter N: "))

counter = 1
total = 0

while counter <= n:
    total = total + counter
    counter = counter + 1

print(f"Sum: {total}")