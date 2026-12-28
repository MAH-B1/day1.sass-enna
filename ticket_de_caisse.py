article=input("Enter youre article: ")
price=float(input("Enter youre price :"))
quantity=int(input("Enter youre quantity :"))
discount_percentage=int(input("Enter youre discount_percentage: "))
total=quantity * price
discount = total * discount_percentage / 100
to_pay = total - discount
print(f"total: {total}DH")
print(f"discount: {discount}DH")
print(f"to_pay: {to_pay}DH")

