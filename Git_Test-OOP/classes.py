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

#***POLYMORPHISM***
#Polymorphism is when a class has multiple forms, and it can successfully take in 3 or more levels of data through that way.

#Duck Typing Is Basically another way to acheive polymorphism using Inheritance
#Object must have the minimum necesasry attributes/methods
#When you don't really inherit on multiple levels, but you instead change the certain names and attributes of the method
#To achieve the effect of them being the same. For instance if a child is missing the minumym attribute to be considered similiar to another class
# or you can't really access it just renaming the functions will do the trick, that is duck typing

#*Aggregation
#This is where one object, has references or data concerning other independent objects

class exchange:
    def __init__(self, company):
        self.company = company
        self.stocks = []

    def addstock(self,stock):
        self.stocks.append(stock)

class stock:
    def __init__(self,stock):
        self.stock = stock

new_york_SEXange = exchange("New York Stock Exchange")
exchange.addstock(stock("Nvidia"))
#see how I am able to add nvidia object into the exchange object?

#*Composition
#Is where you create classes, but use them within a main class, not thorough inheritance, but you literally
#create objects for those seperate classes in a main class, unlike us creating an object
#outside of exchange, but rather within the init function of the main class
#composition typically has a "onwns a" relationship as opposed to "has a"

class Upperbody:
    def __init__(self,name, reps, sets):
        self.name = name
        self.reps = reps
        self.sets = sets

class Lowerbody:
    def __init__(self,name, reps, sets,skip):
        self.name = name
        self.reps = reps
        self.sets = sets
        self.skip = skip
class WKsplit:
    def __init__(self, day, time):
        self.day = day
        self.time = time
        self.Upperbody = Upperbody("curls",5,2) #etc this is how its used
        self.Lowerbody = Lowerbody("squats",5,3) #self.Lowerbody is an object which is now an attribute of this class

#This below is a nested class meaning, that its dependent on two classes inside of eachother, and is better for grouping data . 


class blockchain:
    
    def __init__(self,name,hashspeed):
        self.name = name
        self.hashspeed = hashspeed
        self.coins = []
    
    def listcoins(self):
        for val in self.coins:
            print(val)
    def add_coin(self,name, startingprice):
        temp = coin(name, startingprice)
        self.coins.append(temp)


        class coin:
            def __init__(self, name, startingp):
                self.name = name
                self.startingp = startingp
        
#***Static Method***  
#A static method, is a regular method within that class, typically when you use functions, you have to refer to the instance of the class, but witht eh statci method you don't it automatically belongs to the class not the instance
class ChristmasTree:
    def __init__(self):
        pass
    @staticmethod  #You  need this keyword thing, or else it aint gonna work
    def checktree(treetype):
        if treetype != "fir":
            return "You have a fake tree"

#***Class Method***
#Takes cls as the first parameter representing the class itself.
#Typically this means that you're dealing with data shared across the class, not the instances.
class Presents:

    count = 0
    def __init__(self,packageclr,size):
        self.packageclr = packageclr
        self.size = size
        Presents.count += 1 #NOTe how I used the class name to access that class variable?

    @classmethod
    def numpresents(cls):
        print(cls.count)

#***Property Decorator***
#This is when you use the @property (decorator) to alter the output
#you can also use a setter decorator, by using the name of the function.setter to alter the instances' attribute
#You can also delete attributes, by doing using the name of the function.deleter then have it delete the attribute
# When you are dealing with attributes that you want to change within the class, 
#Preface the attribute with the "_" this will basically make it so that you are making it "private" its good syntaxical practice
class square:
    def __init__(self,width, height):
        self._width = width
        self._height =height

    @property
    def width(self):
        return(f"The Width is: {self._width}cm")

    @property
    def height(self):
        return(f"The Height is: {self._height}cm")

    #Setter method
    #thsi makes it so that you can just access it by instance.width = xyz etc.
    #so you can change stuff outside of just the constructor
    @width.setter
    def width(self,newwidth):
        if newwidth > 0:
            self._width = newwidth
        else:
            print("this must be bigger than 0")

    #this is the same here, witht eh deleter method, thsi way you can control
    #Stuff outside of the constructor
    #here, you can basically delete the attribute by:
    # del instance.width
    @width.deleter
    def wdelete(self):
        del self._width
        print("YOu deleted the damn width")
    


    
        
