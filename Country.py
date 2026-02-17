from Location import Location

# all the info about a particular country
class Country():
    # variables
    save_file = "" # SaveFile object the country is in

    # country data
    number = 0
    tag = "DUMMY"
    name = "DUMMY"
    type = "None"
    possible_tax = 0
    possible_tax_from_locations = 0
    population = 0
    total_produced = 0
    monthly_manpower = 0
    max_manpower = 0
    estimated_monthly_income_trade_and_tax = 0
    estimated_monthly_income = 0
    score_place = 0 # great power score
    adm_score = 0
    dip_score = 0
    mil_score = 0
    number_techs = 0 # ???
    number_institutions = 0 # ???
    historical_population = []
    historical_tax_base = []
    locations = []
    monthly_trade_balance = 0
    monthly_trade_value = 0
    capital = 0 # maybe replace with the location object once I get that working?
    great_power_rank = 0
    monthly_manpower = 0
    monthly_sailors = 0
    max_manpower = 0
    max_sailors = 0
    last_months_tax_income = 0
    crown_estate = 0

    color = [0, 0, 0]

    players = []

    def __init__(self, number=0, name="DUMMY", possible_tax=0, population=0, save_file=""):
        self.number=number
        self.name=name
        self.possible_tax = possible_tax
        self.population = population
        self.save_file = save_file
        self.type = "None"
        self.tag = "DUMMY"
        self.total_produced=0
        self.monthly_manpower = 0
        self.estimated_monthly_income_trade_and_tax=0
        self.score_place = 0
        self.adm_score = 0
        self.dip_score = 0
        self.mil_score = 0
        self.number_techs = 0
        self.number_institutions = 0
        self.historical_population = []
        self.historical_tax_base = 0
        self.locations = []
        self.monthly_trade_balance = 0
        self.monthly_trade_value = 0
        self.capital = 0
        self.great_power_rank = 0 
        self.monthly_manpower = 0
        self.max_manpower = 0
        self.last_months_tax_income = 0
        self.estimated_monthly_income = 0
        self.max_sailors = 0
        self.monthly_sailors = 0
        self.crown_estate = 0

        self.color = [0, 0, 0]

        self.players = []

    # pretends possible tax represents GDP
    def GDP(self):
        return self.possible_tax + self.monthly_trade_value
    
    # finds the sum tax of the provinces the country owns
    def GDP_from_locations(self):
        self.possible_tax_from_locations = 0
        for location in self.locations:
            self.possible_tax_from_locations += location.possible_tax
        return self.possible_tax_from_locations
    
    # divides possible tax by # of people to represent GDP per capita
    def GDP_per_capita(self, from_locations = False):
        # setting for if you want the GDP to be calculated using the sum of the locations
        GDP = 0
        if from_locations:
            if self.possible_tax_from_locations == 0:
                GDP = self.GDP_from_locations()
            else:
                GDP = self.possible_tax_from_locations
            #print(self.possible_tax_from_locations)
        else:
            GDP = self.possible_tax
        if self.population<=0 or GDP==0:
            return 0
        else:
            return GDP/self.population
    
    # turns historical population and GDP data into a list of gdp per capitas
    def historical_GDP_per_capita(self):
        output = self.historical_tax_base[:]
        for i in range(len(self.historical_population)):
            if self.historical_population[i] != 0:
                output[i] /= self.historical_population[i]
            else:
                output[i] = 0
        return output
    
    # checks if a location is elligible to be added before doing so
    def add_location(self, location):
        can_add = (Type(location) == Location)
        for sLocation in self.locations():
            if sLocation.number == location.number:
                can_add = False

        if can_add:
            Locations.append(location)
        
        return can_add
    
    # returns a string representing values of all the variables within the country
    ### DEPRECIATED ###
    def CSV_line(self):
        return f"{data_line}"
    
    # returns a comma delimited string describing the order variables within the country are printed in
    def CSV_order(self):
        output = ""
        for at in self.__dict__:
            if type(getattr(self, at)) in (int, str, float):
                output += (at + ",")
        return output[:-1]

    # throws all relevent data about a country into a list
    def data_line(self):
        output = []
        for at in self.__dict__:
            if type(getattr(self, at)) in (int, str, float):
                output.append(getattr(self, at, 0))
        return output
    
    # a function that estimates the growth rate of a country's GDP per capita
    # by reversing a the compound interest formula
    def estimate_compounded_growth_rate(self):
        # prevents errors, like if tax base is blank or population is 0
        if len(self.historical_tax_base) > 2 and (self.historical_population[1] != 0 and self.historical_population[-1] != 0):
            return ((self.historical_tax_base[-1]/self.historical_population[-1]) / (self.historical_tax_base[1]/self.historical_population[1]))**(1/(self.save_file.date.year - 1337)) - 1
        else: return 0
    
    # returns income per capita
    def income_per_capita(self):
        if self.population > 0:
            return self.estimated_monthly_income/self.population
        return 0
    