num = []


for i in range(5):
    a = int(input("enter the number"))
    num.append(a)


for a in range(len(num)):
    for b in range(a+1,len(num)):
        if(num[a]>num[b]):
            num[a],num[b]=num[b],num[a]

print(num)