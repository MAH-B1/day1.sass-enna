


total=0
n=2
for n in range(1, 4):
    total+=n
    print("total", total, "n", n)

for n in range (1, 10, ):
    if n==4:
        continue
    if n==9:
        break
    print(n)

while True:
    word = input ("Enter the word: ")
    if word=="stop":
        print("corect word")
        break
    else:
        print("incorect word")