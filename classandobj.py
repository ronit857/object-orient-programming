class SharmaVishnu: # blue print of object
    a = 12 # class ke ander variable ko khethe haii --> attributes
    def sample(): # class ke ander ke function ko kehthe hai --> methods
        print("this is sample function")
    def sample2():
        print("this is sample2 function")
SharmaVishnu.sample()
SharmaVishnu.sample2()
print(SharmaVishnu.a)

class animal:
    # attribute
    name = "animal"

    #method
    def greet(self):  #ki jab bhi class ke under ke function ko object ke help se xcall karoge toh ek parameter set karna hoga
        print("this is animal class")

a = animal() # here a is object

a.greet()
print(a.name)

class sample:
    def greet(self):
        print("this is ----class")

    def add(self):
        a =1 
        b = 2
        return a+b


obj = sample()
obj.greet()
print(obj.add())

