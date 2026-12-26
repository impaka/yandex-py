import math

corner = float(input())
side_one = float(input())
side_two = float(input())
side_three = float(input())

coefficient = math.sin(math.radians(corner)) / side_one

coefficient_two = coefficient * side_two
coefficient_three = coefficient * side_three

print(coefficient_two, coefficient_three)