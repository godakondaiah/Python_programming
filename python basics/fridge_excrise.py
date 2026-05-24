#if temp is <0 fridge is cool|temp<4 firdgs is ok|temp<6 fridge is heat|temp>6 fridge is broken
temp=float(input("enter temprature"))
status="broken"
if temp<0:
    status ="fridge is cool"
elif temp<=4:
    status="fridge is ok"
elif temp<6:
    status="fridge is heat"
else:
    status="fridge is broken"
print(status)