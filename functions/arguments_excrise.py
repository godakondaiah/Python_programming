#write a function by following below conditions
#it takes one or more position arguments
#it takes 0 or more variable args
#it takes 0 or more keyword args 
#and print all the params

def print_details(name,*scholl_details,**subject_marks):
    print("========type details ================")
    print("var agrs param types : "+str(type(scholl_details)))
    print("keyword agument types: "+str(type(subject_marks)))


    print("name : "+name)

    print("====================School Details==============")
    for details in scholl_details:
        print(details)
    print("===========Sub details ===============")
    for i in subject_marks:
        print(i," marks : ",str(subject_marks.get(i)))
def main():
    print_details("john","zphs school","vissannapeta",2345,telug=90,english=84,maths=46)

main()