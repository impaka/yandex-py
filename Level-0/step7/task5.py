import math

command = str(input())
num_one = float(input())
num_two = float(input())

if command == "hyp":
    res = math.sqrt((num_one ** 2) + (num_two ** 2))
    print(f"{res:.3f}")

if command == "kat":
    res = math.sqrt((num_one ** 2) - (num_two ** 2))
    print(f"{res:.3f}")