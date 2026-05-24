#!.\venv\Scripts\python
#This programe is to convert temprature from fahrenheit to centigrate
#formula (80°F − 32) × 5/9 = 26.667°C
temprature_f=float(input("enter temprature in fahrenheit :"))
temprature_c=(temprature_f-32)*(5/9)
print("Temprature in cenigade : "+str(temprature_c))

