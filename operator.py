import sys

type=sys.argv[1]

if type =="t2.micro":
    print("1 vCPU, 1 GiB RAM")
elif type=="t2.medium":
    print("2 vCPU, 4 GiB RAM")
elif type=="t2.large":
    print("2 vCPU, 8 GiB RAM")
else:
    print("invalid type")
