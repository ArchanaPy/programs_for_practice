#swap 2 number without 3 rd variable

no1 = int(input("Enter first number "))
no2 = int(input("Enter second number "))

print(".....2 numbers before swap.....")
print("no1 = ",no1)
print("no2 = ",no2)

no2=no2+no1
no1= no2-no1
no2= no2-no1

print(".....2 numbers after swap.....")
print("no1 = ",no1)
print("no2 = ",no2)