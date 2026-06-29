class Vehicle:
    def __init__(self,make,model):
        self.make = make
        self.model = model

    def info(self):
        print(f"{self.make} : {self.model}")



class Car(Vehicle):
      def __init__(self,make,model,doors):
           super().__init__(make,model)
           self.doors = doors
      def info(self):
           super().info()
           print(f"Number of doors : {self.doors}")

class Motorcycle(Vehicle):
     pass

p1 = Car("Porsche", 911,5)
p2 = Motorcycle("BMW", "XYZ")
p1.info()
p2.info()