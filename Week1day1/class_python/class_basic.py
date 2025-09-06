class House:
    def name(self):
        print("This will be a house for poor people")
    def decoration(self, color):
        print("my house will be printed in " + color)
    
#instantiation
what_is_it = House()

#1st way to call the method
House.name(what_is_it)

# 2nd way to call the method
what_is_it.name()

what_is_it.decoration("blue")


        