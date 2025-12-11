amount =float(input("enter your price amount :"))
disc = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))

price_after_dis = amount - amount*(disc/100)
final_price = price_after_dis(1+(tax/100))

print(final_price)