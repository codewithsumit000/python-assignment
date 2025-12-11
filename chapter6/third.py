list = []


for i in range(7):
    a= int(input("enter number"))
    list.append(a)


even = []
for i in list:
    if i%2==0:
        even.append(i)


g_avg = [i for i in list if i>sum(list)/len(list)]



print("user enter list ",list)
print("even list ",even)
print("greater then avg list ",g_avg)
