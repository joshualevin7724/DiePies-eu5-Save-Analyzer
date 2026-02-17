# 

# class to represent the "bucket" formed by all the members of an estate in a province
class Bucket():
    
    # variables
    type = ""   # nobles, bughers, peasants, etc.
    tax = 0     # the tax they pay
    population_ratio = 0 # I think this is the population in 1000s but I'm too lazy to confirm
    produced = 0# something to do with things being made

    # constructor
    def __init__(self, type="DUMMY", tax=0, population_ratio=0):
        self.type = type
        self.tax = tax
        self.population_ratio = population_ratio
        self.produced = 0

    