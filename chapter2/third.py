print("enter your mothly expenses in this part :")


food = int(input("food : "))
rent = int(input("rent : "))
travel = int(input("travel : "))
shoppinh= int(input("shopping : "))
other = int(input("other : "))
expenses = [food, rent, travel, shoppinh, other]


total = sum(expenses)
avg = total/len(expenses)

print(total)
print(avg)