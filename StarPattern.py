for i in range(1,8):
    for j in range(i):
        print("*", end="")
    print()


count=[2000, 500, 200, 100, 50, 20, 10]
amount=int(input("Enter the amount: "))
xyz={}
for i in count:
    if amount>=i:
        xyz[i]=amount//i
        amount=amount%i
print(xyz)