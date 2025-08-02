from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
     pass
class dog(Animal):
    def move(self):
        print("Dog can bark")
class cat(Animal):
    def move(self):
        print("Cat can meow")
class snake(Animal):
    def move(self):
        print("Snake can hiss")
class lion(Animal):
    def move(self):
        print("lion can roar")
a= dog()
a.move()
b= cat()
b.move()
c= snake()
c.move()    
d= lion()
d.move()
