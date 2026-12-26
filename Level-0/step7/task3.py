import math

radius = float(input())
comand = int(input())

if comand == 1:
    print(2 * math.pi * radius)

if comand == 2:
    print(math.pi * (radius ** 2))

if comand == 3:
    print(4 * math.pi * (radius ** 2))