"""
write a program that asks the uses three questions
Ask the user
1.Are you a student?
2.Do you have a pets?
3.Do you smoke?

the programm automatically decides whether a property you ve applied to rent is available to you.
it should print an apporiate response , like "property available" or "property unavailable"

the programme applies these criteria 
if you're student,you can only rent.the property if you don't have pets and don't smoke
if your not student you can rent the property if you smoke or have pets,but not if you

"""
is_student=input("Are you a student Y/N ?")
have_pets=input("Do you have pets Y/N?")
is_smoke=input("Do you smoke Y/N?")
student =is_student=="Y"
pets=have_pets=="Y"
smoke=is_smoke=="Y"
can_rent=False
#student_can_rent= student and not pets and not smoke
    #can_rent=True
#non_student_can_rent= not student and  not (smoke and pets)
#print(student_can_rent)
#print(non_student_can_rent)
if student:
    print("if block executed")
    if pets or smoke: 
        can_rent=False
    else:
        can_rent=True
else:
    print("else block executed")
    if smoke and pets:
        can_rent=True
    else:
        can_rent=False
print(" Student can Rent :"+ str(can_rent))
       
