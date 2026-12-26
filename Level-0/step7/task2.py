sides_one = float(input())
sides_two = float(input())
sides_three = float(input())

if sides_one >= sides_two + sides_three:
    print("Не существует.")
elif sides_two >= sides_one + sides_three:
    print("Не существует.")
elif sides_three >= sides_one + sides_two:
    print("Не существует.")
else:
    print("Существует.")
