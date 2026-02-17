# stores info about a location
class Location():
    # variables
    number = 0
    name = "DUMMY"
    possible_tax = 0
    owner = None           # country object
    controller = 0
    religion = 0
    market = 0
    previous_owner = 0
    rank = ""
    raw_material = ""
    raw_material_worker = 0
    prosperity = 0
    development = 0
    control = 0
    proximity = 0
    province = 0
    population_buckets = []

    # constructor
    def __init__(self, number=0, name="DUMMY", possible_tax=0, owner=None):
        self.number = number
        self.name = name
        self.possible_tax = possible_tax
        self.owner = owner
        self.controller = 0
        self.religion = 0
        self.market = 0
        self.previous_owner = 0
        self.rank = ""
        self.raw_material = ""
        self.raw_material_worker = 0
        self.prosperity = 0
        self.development = 0
        self.control = 0
        self.proximity = 0
        self.province = 0
        self.population_buckets = []

    # so I don't have to think
    def get_owner_number(self):
        if isinstance(self.owner, int):
            return self.owner
        elif self.owner == None:
            return 0
        return self.owner.number

    # so I don't have to think (but as a string)
    def get_owner_name(self):
        if isinstance(self.owner, int):
            return str(self.owner)
        elif self.owner == None:
            return "DUMMY"
        return self.owner.name

    # also kinda cool
    def get_population(self):
        return sum([x.population_ratio for x in self.population_buckets])
    
    # cool
    def get_GDP_per_capita(self):
        pop = self.get_population()
        if pop <= 0:
            return 0
        return self.possible_tax / pop