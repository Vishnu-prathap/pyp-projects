import math
a1,a2 = input("Enter the coordinates: x1,x2").split()
b1,b2 = input("Enter the coordinates: y1,y2").split()
# print(a1,a2,b1,b2)
a1 = int(a1)
a2 = int(a2)
b1 = int(b1)
b2 = int(b2)

dist = math.sqrt(int((a1-a2)**2 + (b1-b2)**2))
print(dist)