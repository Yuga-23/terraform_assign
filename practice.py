# str1 ="yuga"
# str2='ndhar'
# output = str1+" "+str2
# print(output)

arn='arn:aws:iam::123456789012:user/john'
user=arn.split("/")[1]
print(user)

up = 'yuga'
cap=up.capitalize()
print(cap)

up = 'yuga'
cap=up.upper()
print(cap)

up = 'YUga'
cap=up.lower()
print(cap)

up = 'YUGA'
cap=up.casefold()
print(cap)

up = 'YUGA'
cap=up.replace('A','a')
print(cap)

up = '         g      YUGA                '
cap=up.strip()
print(cap)


text ="I'm practicing python in vscode "
substring='is'
if substring in text:
    print("substring is found")
else:
    print("substring is not found")

text ="I'm practicing python in vscode"
print(len(text))