class Vehicle:
    def __init__(self, name, maxspeed,minispeed):
        self.name = name
        self.maxspeed = maxspeed
        self.minispeed = minispeed
        

class Bus(Vehicle):
    pass

school_bus = Bus("School Bus", 100, 12)
print("Vehicle name:", school_bus.name, "Maximum Speed:", school_bus.maxspeed, "Minimum Speed:", school_bus.minispeed)
