class Engine:
    def __init__(self, hp): self.hp = hp
    def start(self): return f"{self.hp} hp engine started"

class Car:
    def __init__(self, hp):
        self.engine = Engine(hp)       # composition: Car owns it
    def start(self):
        return self.engine.start()     # delegate the work

print(Car(110).start())
