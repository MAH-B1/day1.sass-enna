import math

x1_point=int(input("Enter the x1_point: "))
y1_point=int(input("Enter the y1_point: "))
x2_point=int(input("Enter the x2_point: "))
y2_point=float(input("Enter the y2_point: "))
distance=math.sqrt(x2_point - x1_point) ** 2 + (y2_point - y1_point)** 2
print("la distance entre les deux poit et",distance)
