#1. classmethod
#2. staticmethod
class animal:
    name ="dog" # class attribute
    # instance(object) can never chnage your class attributes
    @classmethod
    def change(cls,new): # self -> object
        cls.name = new
        print(cls.name)

cheeta = animal()
cheeta.change("cat")
print(animal.name)

#2. staticmethod
class sharmavishnu:
    @staticmethod   # independent of object, mtlb object banr yah na bane ghanta fark nhi padta
    def menu():
        print("paneer khulche")
        print("paneer tikka")
        print("paneer cheese sandwich")
        print("cold coffee")

new_market = sharmavishnu()
new_market.menu()