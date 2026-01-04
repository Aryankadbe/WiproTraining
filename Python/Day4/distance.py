import math

x1, y1 = 1, 1
x2, y2 = 2, 4
x3, y3 = 3, 6


d1 = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
d2 = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)

total_distance = d1 + d2

print("Distance between point 1 and 2:", d1)
print("Distance between point 2 and 3:", d2)
print("Total distance:", total_distance)
