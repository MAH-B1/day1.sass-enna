first_number=int(input("enter N1: "))
second_number=int(input("enter N2: "))

if first_number==0 or second_number==0:
    print("null")
elif (first_number<0 and second_number>0 or first_number>0 and second_number<0):
    print("negative product")
else:
    print("positive product")    