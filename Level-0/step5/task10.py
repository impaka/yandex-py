str1 = input()
str2 = input()
str3 = input()
str4 = input()
str5 = input()

strings = [str1,str2,str3,str4,str5]
short_len = min(strings, key=len)
long_len = max(strings,key=len)

print(short_len)
print(int(len(long_len) / len(short_len)))