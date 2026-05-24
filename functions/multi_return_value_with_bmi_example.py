def get_details():
    height=float(input("enter person height in meters  : "))
    weight=float(input("enter person height in kgs  : "))
    bmi=weight/(height*height)
    tmp=height,weight,bmi
    return tmp
def main() :
    tmp=get_details()
    print("type of multi return value :"+str(type(tmp)))
    for i in tmp:
        print(i)

main()

