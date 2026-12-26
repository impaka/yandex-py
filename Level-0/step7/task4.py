import math

radius =  float(input())
h = float(input())

bottom_barrel = math.pi * (radius ** 2)
volume = bottom_barrel * h

print(f"{volume:.4f}")
