import math

a = float(input())
b = float(input())
c = float(input())

discriminant = (b ** 2) - 4 * a * c

if discriminant < 0:
    print("None")
elif discriminant == 0:
    x = (-b + math.sqrt(discriminant)) / (2 * a)
    print(x)
elif discriminant > 0:
    x1 = (-b - math.sqrt(discriminant)) / (2 * a)
    x2 = (-b + math.sqrt(discriminant)) / (2 * a)
    min_res = min([x1, x2])
    max_res = max([x1, x2])
    print(f"{min_res:.5f}".rstrip("0"), f"{max_res:.5f}".rstrip("0"))
