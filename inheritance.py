# inheritance
"""
1. single inheritance
2. multiple inheritance -> 2 parent class  and 1 child class
3. multilevel inheritance -> one child
4. hierarchial inheritance
5. hybrid inheritance
"""
class parent:
    def __init__(self):
        print("this is parent class constructor ")
    def greet(self):
        print("this is parent class")
class child(parent):
    def __init__(self):
        print("this is child class constuctor")
    def show(self):
        print("this is child class")

obj = child()
obj.greet()
obj.show()



class factory:
    def __init__(self,name,color):
        self.name = name
        self.color = color

    def show(self):
        print(f" bag has{self.name} and {self.color} color")

class bata(factory):
    def __init__(self,name,color,zips,pocket):
        super(). __init__(name,color)
        self.zips = zips
        self.pocket = pocket
rahul = bata("rahul","pink",2,4)


#2. multiple inheritance ->2parent, 1 child

class father: #parent1
    def __init__(self):
        print("this is father class constructor")
    def greet_father(self):
        print("this is father class")
class mother: #parent2
    def __init__(self):
        print("this is mother class constructor")
    def greet_mother(self):
        print("this is mother class")
class child(mother,father): #child
    # if we have to run constructor
    def __init__(self):
        father.__init__(self) # sabse phle father classc ka constructor will run
        mother.__init__(self) # after father class mother class constructor will be run 
obj = child()
obj.greet_father()
obj.greet_mother()


#3. multilevel inheritance -> one child class become parent class of another parent class
class a:#  super parent class
    def greet(self):
        print("this is a class a")
class b(a):# parent class
    def show(self):
        print("this is class b")
class c(b):# child class
    def detial(self):
        print("this is class c")

obj = c()
obj.greet()
obj.show()
obj.detial()

class ceo: # super parent
    def __init__(self):
        print("this is ceo class constructor")
class manager(ceo): # child, parent class
    def __init__(self):
        super().__init__()
        print("this is manager class constructor")
class empolyee(manager): # child class
    def __init__(self):
        super().__init__()
        print("this is empolyee class constructor")

roy = empolyee()

# hierarchial inheritance
class parent:
    def greet(self):
        print("this is parent class")
class child1(parent):
    pass
class child2(parent):
    pass
obj = child2()
obj.greet()

obj2 = child1()
obj2.greet()

class account:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def detial(self):
        print(f"hello{self.name} you have {self.balance}")
class saving(account):
    def __init__(self,name,balance):
        super().__init__(name,balance)
        print(f"this is saving class constructor {self.name},{self.balance}")
class current(account):
    def __init__(self,name,balance,type):
        super().__init__(name,balance)
        self.type = type
        print(f"this current class constructor {self.name},{self.balance},{self.type}")
obj = current("rahul", 10000, "current")