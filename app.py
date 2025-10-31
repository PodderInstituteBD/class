from abc import ABC, abstractmethod
class car (ABC) :
    def name(self,x):
        print("name",x)

    @abstractmethod
    def price(self,x):
        print("we are inside price")

class vechile(car) :
    def price(self,x):
        print("we are inside price")

object = vechile()

object.name("bugatti")
object.price(100)
