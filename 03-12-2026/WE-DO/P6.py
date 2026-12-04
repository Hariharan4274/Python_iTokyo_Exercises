a=int(input("Enter the exam score: "))
b=int(input("Enter the maximum score: "))
percentage = (a/b)*100
print("{:^6.2f}%".format(percentage).strip())