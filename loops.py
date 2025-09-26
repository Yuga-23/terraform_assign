# list is mutable

# students =["Yuga","Rohit","Sanket","sai","Aniket"]

# students.append("Ankush")
# students.remove("sai")
# students[2] = "Sanket Patil"

# every_list =[1,5,4.5,7,2,"yuga","True"]
# every_list.sort(key=str)
# print(every_list)



# for student in students:
#     print(student)


# tuple is immutable

# s3_bucket_names = ("project-xyz-bucket","project-abc-bucket","project-123-bucket")


# for bucket in s3_bucket_names:
#     print(bucket)



# for i in range(1,10):
#     print("yuga")


if __name__ == '__main__':
    n = int(input())
    if n<0:
        print("non negative number")
    else:
        for i in range(n):
            print(i*i)