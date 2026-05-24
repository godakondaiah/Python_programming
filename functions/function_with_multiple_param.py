
#defalut  function
def greeting():
    print("Hi Welcome to Python worlds ...!")
#function with param
def sayGreetings(name):
    print("Hi " ,name ," How are you ..!")

def sayGreetings_identity(name):
    print(" name id value sayGreetings_identity "+str(id(name)))
#function with return value
def say_greetings(name):

    return "Hi "+name+" How are you doing today"

def say_greetings():
    print("Hi hello how are you")

def main():
    greetings=say_greetings("Sham")
    print(greetings)
    #say_greetings()
    
    #name="Roy"
    #print("id value of name in main"+str(id(name)))
    #sayGreetings_identity(name)

#greeting()
#sayGreetings("john")
main()