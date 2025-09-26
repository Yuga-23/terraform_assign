# input_string=input("Hello, world!")
# print(input_string)

# n=int(input())
# if n%2!=0:
#     print("Weird")
# elif n%2==0:
#     if n in range(2,6):
#         print("not weird")
#     elif n in range(6,21):
#         print("Weird")
#     elif n>20:
#         print("not weird")

# i = 4
# d = 4.0
# s = 'HackerRank '
# i2= int(input())
# d2=float(input())
# s2=input()
# print(int(i+i2))
# print(float(d+d2))
# print(s+s2)

# leap year
# def is_leap(year):
#     leap = False
    
#     if (year % 4 == 0  and year % 100 != 0) or (year % 400 == 0):
#         leap = True
    
#     return leap

# year = int(input())
# print(is_leap(year))

if __name__ == '__main__':
    n = int(input())
    
    for i in range(n):
        i+=1
        print(i)