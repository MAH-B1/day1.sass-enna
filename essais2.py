n = int(input("Nombre:"))
if n % 2 == 0:
    print("Pair")
else:
    print("Impair")

note = 16
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")

note = float(input("Note:"))
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)