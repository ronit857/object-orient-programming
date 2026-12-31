# constructor -> represent by __init__(dunder methods)
# constructor sabse pehle execute hone wale function hai doesnt matter inke upar ya neeche koi function present hai
class SharmaVishnu:
    def greet(self):
        print("this is greet function")
    def __init__(self):
        print("this is constructor function")
    def menu(self):
        print("paneer kulche")
obj = SharmaVishnu()
obj.menu()

class sharmavishnu:
    def __init__(self,name,age):
        self.name = name # instance attribute
        self.age = age
        print("this is constructor function")
        print(self.name)
        print(self.age)
    
    def menu(self):
        print("paneer kulche")
obj = sharmavishnu("rahul",21)
obj.menu()

class bhopal:
    def __init__(self,a,b):
        self.a = a 
        self.b = b
    def greater(self):
        if self.a> self.b:
            print(self.a,"is bada")
        else:
            print(self.b," is bada")
obj = bhopal(10,20)
obj.greater()
