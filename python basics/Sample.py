print("sample")
a=int(input("enter a value: "))
b=int(input("enter b value :"))
c = a + b
print("sum of a and b is :",c)
if(a<b):
    print("a is small")


elif(a == b):
    print("bopth are equal")

else:
    print("b is small")
for i in range(1,10,2):
    if(i==5):
        continue
    print(i)