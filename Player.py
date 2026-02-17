# a class to represent player data
class Player():
    # variables
    countries_played = []
    name = "DUMMY"
    proficiency = "BAD, like, REALLY BAD"
    ids = []

    def __init__(self, country_played=None, name="DUMMY", proficiency="BAD, like, REALLY BAD", id=None):
        if country_played != None:
            self.countries_played.append(country_played)
        
        self.name = name
        self.proficiency = proficiency
        if id != None:
            self.ids.append(id)
    
    # performs proper checks to add a country
    def add_country(self, country):
        if (not country in countries_played) and type(country) == Country:
            countries_played.append(country)
        elif type(country) == str:
            pass
    
    # returns a CSV-style list of all the data returned in the following function
    def CSV_order(self):
        return "name,countries played,proficiency,ids"

    # prints all data in a csv format
    def CSV_line(self):
        output = self.name + ","
        for country in self.countries_played:
            output += (country.name + " ")
        output += ("," + self.proficiency + ",")
        for id in self.ids:
            output += (str(id) + " ")
        
        return output