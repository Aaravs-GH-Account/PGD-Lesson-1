#OOPS-Object Oriented Programming Structure
# Class - blueprint of an object, which has properties and functions of an object
# Objects-instance of a class

class Dog():

    def __init__(self):
            self.name=""
            self.breed=""
            self.height=""
            self.weight=""

    def nameDog(self):
        self.name=input("What is the dog's name?")

    def heightDog(self):
        self.height=input("What is the dog's height?")

    def weightDog(self):
        self.weight=input("What's the dog's weight")

    def breedDog(self):
        self.breed=input("What's the dog's breed?")

    def showDetails(self):
        print('Name: ',self.name)
        print('Weight: ',self.weight)
        print('Height: ',self.height)
        print('Breed: ',self.breed)

    def Bark(self):
        print("Woof Woof!")

    def newDog(self):
        a=input('Is this the dog you want?')
        if a=='Yes' or a=='yes':
            print('Woof Woof!')
        else:
            print('Restart the program if you want a different dog!')     

#objects
dog1=Dog()
dog1.nameDog()
dog1.heightDog()
dog1.weightDog()
dog1.breedDog()
dog1.showDetails()
dog1.Bark()
dog1.newDog()