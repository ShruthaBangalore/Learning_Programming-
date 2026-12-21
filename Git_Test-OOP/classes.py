#Classes are the base frameowrk for constructing objects

#Here i'm importing abstractmethods to create frameworks for classes, its like frameworks^2 in a way.
from abc import ABC,  abstractmethod


#Here is an abstract class
class Human(ABC):

    @abstractmethod
    #You gotta call the @ before you go ahead and create an abstract method
    def speak(self):
        pass

    @abstractmethod
    def sleep(self):
        pass

#Here is the abstract class in action, they must actually define those methods
class Professors(Human):

    def speak(self):
        print(f"My Name is Alex")

    def sleep(self):
        print("Professor is sleeping.")

 













#This functions via inheritance
class Buddy(Human):
    pass
class Sport:
    #Class Variables are variables that you can set equal to values in the class, and can just access through the class instead of the instance of class. 

    is_Sport = True
    NumofSports = 0

    def __init__(self, name, player, difficulty, elo):
        self.name = name
        self.player = player
        self.difficulty = difficulty
        self.elo = elo
        #YOu can also perform any code within the box, and since this block is executed when you create an object the num of sports works that way. 
        Sport.NumofSports +=1 

    def play(self):
        print(f"You are now playing {self.name}")

    def watch(self):
        print(f"You are watching{self.player} play {self.name}")

    def descriibe(self):
        print(f"{self.name} is a poplar sport, and the most popular player is {self.player}, usually playing this sport you need an elo of {self.elo}")

#Inheritance
#here, you're basically reusing class code for different classes, this means that you can have a mega class, and have sub classes inherit attributes and constructors and functions. much like a Child(Parent)
#Example:

class Friends():
    def __init__(self, name, grade, unc):
        self.name = name 
        self.grade = grade 
        self.is_unc = unc

    def introduce(self):
        print(f"Hello my name is {self.name}, and I'm currently in {self.grade} grade.")

    def unc(self):
        if self.is_unc:
            print("I am an Unc")
        else:
            print("I'm not an Unc")

#This is a Child class that will inherit from the parent class

class roomates(Friends):
    #***SUPER()*** USED HERE
    #Here we can use Super to pull the __init__ method from friends, because they share these methods/attributes
    #You can do the same with other functions
    def __init__(self, name, grade, unc, dirtyassroomate):
        #What super is doing here, is allowing me to actually write my child's init, while still inheriting from the parent's init
        super().__init__(name, grade, unc)
        self.dirtyassroomate = dirtyassroomate
        if name == "alex" or name == "Alexander" or name == "Alex":
            self.dirtyassroomate = True
        

    def speak(self):
        print(f"My name is {self.name} and i'm a Roomate")
    #See how i'm accessing the name attribute, though i don't have that framework built in roomates()? That's becase it inherited it from the Original Friends one. 


#Multiple Inheritance, this is where the children classes can inherit from more than one class.
class Bedbuddy(Friends,roomates):
    def talk(self):
        print("Im a bed Bedbuddy")

#Multi-Level Inheritance, is when a parent inherits from another parent(grand parent ahh)
#So in our example, when a parent class, roomates() inherited from friends(that's multilevel)
#usually the top most one has the initilization function
# Thus, Friends is the grandparent

