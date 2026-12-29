import math

x1 = float(input("entrez x1: "))
y1 = float(input("entrez y1: "))

x2 = float(input("entrez x2: "))
y2 = float(input("entrez y2: "))

distance = 0
a = x2 - x1
b = y2 - y1
c = a**2 + b**2
distance = math.sqrt(c)


print(f"x1 :{x1}")
print(f"y1 :{y1}")
print(f"x2 :{x2}")
print(f"y2 :{y2}")

print(f"Distance :{distance:.2f}")


