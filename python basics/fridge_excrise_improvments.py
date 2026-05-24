#if temp is <0 fridge is cool|temp<4 firdgs is ok|temp<6 fridge is heat|temp>6 fridge is broken
temp=float(input("enter temprature"))
STATUS_COOL="fridge is cool"
STATUS_OK="fridge is ok"
STATUS_HEAT="fridge is heat"
STATUS_BROKEN="fridge is broken"
if temp<0:
    status =STATUS_COOL
elif temp<=4:
    status=STATUS_OK
elif temp<6:
    status=STATUS_HEAT
else:
    status=STATUS_BROKEN
print(status)