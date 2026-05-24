#!.\venv\Scripts\python
correct_password="hello123"
is_valid_user=False
for i in range(0,3):
    password=input("enter password : ")
    if(password == correct_password):
      is_valid_user=True
      break
    else:
       print("enter valid password")
if is_valid_user:
   print("user is authorized user")
else:
    print("access denied")
    