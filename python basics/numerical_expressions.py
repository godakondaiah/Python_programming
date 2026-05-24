#This program is to find avrage marks of student in 3subjects
sub1=int(input("enter subject1 marks : "))
sub2=int(input("enter subject2 marks : "))
sub3=int(input("enter subject3 marks : "))
#avg=sub1+sub2+sub3/3
#need operator preceedence
avg=(sub1+sub2+sub3)/3
print("avrage of marks "+str(float(avg)))