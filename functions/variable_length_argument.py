def details(name,*param):
    print("name",name)
    print(type(param))
    for i in param:
        print(i)

def main():
    details("john","rrr",123,"Grade")
    details("vishnu",123,"kkk","goud")
main()