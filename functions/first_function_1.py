#function with valiable args and keyword args
def student_details(name,*address,**subjects):
    print("param 1 type :",type(name))
    print("param 2 type :",type(address))
    print("param 3 ll" " :",type(subjects))
    print("name : "+name)
    for i in address:
        print(i)

    for sub in subjects:
        print("subject  "+subjects.get(sub))

def main():
        print("**** started ****")
        student_details("ajay","hyd","TG",sub1="telugu",sub2="hindi",sub3="eng")

main()
