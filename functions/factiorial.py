
def factorial(number):
    fact=1
    while(number>1):
       # fact=number*(number-1)
       fact=fact*number
       #factorial(number-1)
       number=number-1
    return fact

def main():
    num=factorial(5)
    print("factiorial of number is :"+str(num))
main()
