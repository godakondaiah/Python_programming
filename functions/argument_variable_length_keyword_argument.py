def description(name,**details):
    print("name",name)
    print(type(details))
    for i in details:
        print(i +" value is :"+str(details.get(i)))

def main():
    description("john",age=10,marks=59)

main()

