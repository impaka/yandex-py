import math

n = int(input())
i = int(input())

bit = n * i
byte = math.ceil(bit / 8)

if byte < 1024:
    print(byte, "байт")

else:
    integer_byte = byte // 1024
    remainder = byte % 1024
    if remainder == 0:
        print(integer_byte, "Кбайт")
    else:
        print(integer_byte, "Кбайт", "и", remainder, "байт")