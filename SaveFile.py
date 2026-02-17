# Joshua Levin 1/9/2026

from Country import Country
from Location import Location
from Player import Player
from Bucket import Bucket
from datetime import datetime
from matplotlib import pyplot as plt

# contains all the info about the save
class SaveFile():
    # variables
    name = "self"
    countries = []
    locations = []
    players = []

    date = datetime(1337, 4, 1)

    # class declaration
    def __init__(self, save_file = " ", name="self"):
        self.name = name


        # save file analysis, if one is provided
        if save_file != " ":
            pass
            # opens the save file as a list of lines
            save_lines = open(save_file, "r", encoding="utf_8").readlines()

            # finds the location of all the sections within that list
            sections = {}
            for i in range(len(save_lines)):
                if not (save_lines[i][0] == "\t" or save_lines[i][0] == "}" and not save_lines[i] in sections.keys()):
                    sections[save_lines[i][:-3]] = i

            # pulls country data from save file
            # finds the location of the "database" 2nd level partition within countries
            real_country_start = 1
            for i in range(sections["countries"], sections["market_manager"]):
                if save_lines[i][:-3] == "\tdatabase":
                    real_country_start = i
                    break

            # pulls info about the save in general
            for i in range(sections["metadata"], sections["variables"]):
            
                # gets the date of the save
                # down to the hour, though idk if that helps anything
                if save_lines[i][:len("\tdate=")] == "\tdate=":
                    split_time = save_lines[i].split("=")[-1][:-1].split(".")
                    if len(split_time) == 4:
                        self.date = datetime(int(split_time[0]), int(split_time[1]), int(split_time[2]), int(split_time[3]))
                    else:
                        self.date = datetime(int(split_time[0]), int(split_time[1]), int(split_time[2]))
                elif save_lines[i] == "\tcompatibility={\n":
                    break # stops the loop so I can be sane reading print statements

            # creates countries with the requisite info within the relevent 2nd-level partition
            for i in range(real_country_start, sections["market_manager"]):

                if save_lines[i][:2] == "\t\t" and save_lines[i][2] != "\t" and save_lines[i][-2:] != "}\n"  and save_lines[i][-6:] != "=none\n":
                    self.countries.append(Country(int(save_lines[i][2:-3]), save_file=self))
                elif save_lines[i][:len("\t\t\tcurrent_tax_base=")] == "\t\t\tcurrent_tax_base=":
                    self.countries[-1].possible_tax = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tlast_months_population=")] == "\t\t\tlast_months_population=":
                    self.countries[-1].population = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tcountry_name=")] == "\t\t\tcountry_name=" or save_lines[i][:len("\t\t\t\tname=")] == "\t\t\t\tname=":
                    self.countries[-1].tag = save_lines[i].split("=")[1][1:-2]
                elif save_lines[i][:len("\t\t\thistorical_tax_base={")] == "\t\t\thistorical_tax_base={":
                    self.countries[-1].historical_tax_base = [float(x) for x in save_lines[i+1][4:-1].split(" ")]
                    i += 1
                elif save_lines[i][:len("\t\t\thistorical_population={")] == "\t\t\thistorical_population={":
                    self.countries[-1].historical_population = [float(x) for x in save_lines[i+1][4:-1].split(" ")]
                    i += 1
                elif save_lines[i][:len("\t\t\t\tscore_rating=")] == "\t\t\t\tscore_rating=":
                    #print(save_lines[i+1].split("=")[-1], end="") # for testing
                    try: # idk why but this has errors
                        self.countries[-1].adm_score = float(save_lines[i+1].split("=")[-1][:-1])
                        self.countries[-1].dip_score = float(save_lines[i+2].split("=")[-1][:-1])
                        self.countries[-1].mil_score = float(save_lines[i+3].split("=")[-1][:-1])
                    except:
                        pass
                    i += 3
                elif save_lines[i][:len("\t\t\t\tscore_place=")] == "\t\t\t\tscore_place=":
                    self.countries[-1].score_place = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\testimated_monthly_income_trade_and_tax=")] == "\t\t\testimated_monthly_income_trade_and_tax=":
                    self.countries[-1].estimated_monthly_income_trade_and_tax = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\testimated_monthly_income=")] == "\t\t\testimated_monthly_income=":
                    self.countries[-1].estimated_monthly_income = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tcountry_type=")] == "\t\t\tcountry_type=":
                    self.countries[-1].type = save_lines[i].split("=")[-1][:-1]
                elif save_lines[i][:len("\t\t\tmonthly_trade_value=")] == "\t\t\tmonthly_trade_value=":
                    self.countries[-1].monthly_trade_value = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmonthly_trade_balance=")] == "\t\t\tmonthly_trade_balance=":
                    self.countries[-1].monthly_trade_balance = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tcapital=")] == "\t\t\tcapital":
                    self.countries[-1].capital = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tgreat_power_rank=")] == "\t\t\tgreat_power_rank=":
                    self.countries[-1].great_power_rank = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmax_manpower=")] == "\t\t\tmax_manpower=":
                    self.countries[-1].max_manpower = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmax_sailors=")] == "\t\t\tmax_sailors=":
                    self.countries[-1].max_sailors = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmonthly_manpower=")] == "\t\t\tmonthly_manpower=":
                    self.countries[-1].monthly_manpower = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmonthly_sailors=")] == "\t\t\tmonthly_sailors=":
                    self.countries[-1].monthly_sailors = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tlast_months_tax_income=")] == "\t\t\tlast_months_tax_income":
                    self.countries[-1].last_months_tax_income = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\ttotal_produced=")] == "\t\t\ttotal_produced":
                    self.countries[-1].total_produced = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i] == "\t\t\tcolor=rgb {\n":
                    self.countries[-1].color = [int(x) for x in save_lines[i+1][3:-1].split(" ")]
                elif save_lines[i][:len("\t\t\t\t\tcrown_estate=")] == "\t\t\t\t\tcrown_estate":
                    self.countries[-1].crown_estate = float(save_lines[i].split("=")[1][:-1])

            # pulls from localization to find names for countries based off tags
            # turns localization into a dictionary
            localizer = open("C:\\Program Files (x86)\\Steam\\steamapps\\common\\Europa Universalis V\\game\\main_menu\\localization\\english\\country_names_l_english.yml", "r", encoding="utf8").readlines()
            country_names = {}
            for i in range(1, len(localizer)):
                country_names[localizer[i].split(":")[0][1:]] = localizer[i].split(":")[-1].split("#")[0][2:-2]
            # associates each country with the localization
            for country in self.countries:
                try: # in case there is no localization for the country
                    country.name = country_names[country.tag]
                except:
                    pass

            # checks if countries are being played
            for i in range(sections["event_manager"], sections["game_rules"]):
                # check if start of new instance
                if save_lines[i] == "played_country={\n":
                    # check the player of that instance
                    player_index = self.find_player(save_lines[i+1][7:-2])
                    country_index = max(self.find_country(int(save_lines[i+4][9:-1])), 0)
                    if player_index == -1:# if new, create a new Player and add it to list
                        self.players.append(Player(self.countries[country_index], save_lines[i+1][:-2], save_lines[i+5][20:-1], save_lines[i+2][4:-1]))
                        self.countries[country_index].players.append(save_lines[i+1][7:-2])
                    else: # else, add data to existing player
                        print(player_index)
                        self.players[player_index].add_country(self.countries[country_index])
                        self.players[player_index].add_id(save_lines[i+2][4:-1])
                    i+=4
                pass
            
            # pulls location data from save file
            for i in range(sections["locations"], sections["disease_outbreak_manager"]):
                
                if save_lines[i][:2] == "\t\t" and save_lines[i][2] != "\t" and save_lines[i][-3:] == "={\n":
                    self.locations.append(Location(save_lines[i][2:-3]))
                elif save_lines[i][:len("\t\t\towner=")] == "\t\t\towner=":
                    for country in self.countries:
                        # sets the owner country to be a number
                        # but only if it can't find a country object to link it to instead
                        self.locations[-1].owner = int(save_lines[i].split("=")[1][:-1])
                        # but actually I don't want to handle that, so I'm just gonna have it default to None
                        if country.number == self.locations[-1].owner:
                            country.locations.append(self.locations[-1])
                            self.locations[-1].owner = country
                            break
                elif save_lines[i][:len("\t\t\tpossible_tax=")] == "\t\t\tpossible_tax=":
                    self.locations[-1].possible_tax = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\ttax=")] == "\t\t\ttax=":
                    self.locations[-1].tax = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tmarket=")] == "\t\t\tmarket=":
                    self.locations[-1].market = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\treligion=")] == "\t\t\treligion=":
                    self.locations[-1].religion = int(save_lines[i].split("=")[1][:-1]) # hopefully I can replace this with an actual call to a religion object
                elif save_lines[i][:len("\t\t\tculture=")] == "\t\t\tculture=":
                    self.locations[-1].culture = int(save_lines[i].split("=")[1][:-1]) # hopefully I can replace this with an actual call to a culture object
                elif save_lines[i][:len("\t\t\tcontroller=")] == "\t\t\tcontroller=":
                    self.locations[-1].controller = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tprevious_owner=")] == "\t\t\tprevious_owner=":
                    self.locations[-1].previous_owner = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\trank=")] == "\t\t\trank=":
                    self.locations[-1].rank = str(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\traw_material=")] == "\t\t\traw_material=":
                    self.locations[-1].raw_material = str(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\traw_material_workers=")] == "\t\t\traw_material_workers=":
                    self.locations[-1].raw_material_workers = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tprosperity=")] == "\t\t\tprosperity=":
                    self.locations[-1].prosperity = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tdevelopment=")] == "\t\t\tdevelopment=":
                    self.locations[-1].development = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tcontrol=")] == "\t\t\tcontrol=":
                    self.locations[-1].control = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tproximity=")] == "\t\t\tproximity=":
                    self.locations[-1].proximity = float(save_lines[i].split("=")[1][:-1])
                elif save_lines[i][:len("\t\t\tprovince=")] == "\t\t\tprovince=":
                    self.locations[-1].province = int(save_lines[i].split("=")[1][:-1])
                elif save_lines[i] == "\t\t\testate_tax={\n":
                    # goes through all the estate taxes and creates new buckets with them
                    i += 1
                    while not save_lines[i] == "\t\t\t}\n":
                        self.locations[-1].population_buckets.append(Bucket(save_lines[i].split("=")[0][4:-7], float(save_lines[i].split("=")[1][:-1])))
                        i += 1
                elif save_lines[i] == "\t\t\tpopulation={\n":
                    # goes through all the population buckets and throws all the extra info in there
                    i += 2
                    while (not save_lines[i][:len("\t\t\t\t}")] == "\t\t\t\t}") and i < sections["disease_outbreak_manager"]:
                        #print(save_lines[i])
                        # goes through an specific bucket
                        if save_lines[i][:len("\t\t\t\t\t")] == "\t\t\t\t\t" and save_lines[i][5] != "\t":
                            # finds the bucket we're throwing this data into
                            bucket = None
                            for buk in self.locations[-1].population_buckets:
                                if buk.type == save_lines[i][5:-3]:
                                    bucket = buk
                                elif save_lines[i][5:-3] == "":
                                    pass
                            if bucket == None: # creates a new bucket if it doesn't already exist
                                self.locations[-1].population_buckets.append(Bucket(save_lines[i][5:-3]))
                                bucket = self.locations[-1].population_buckets[-1]
                            
                            # grabs the data for a bucket
                            while not save_lines[i][:len("\t\t\t\t\t}")] == "\t\t\t\t\t}":
                                if save_lines[i][:len("\t\t\t\t\t\tpopulation_ratio=")] == "\t\t\t\t\t\tpopulation_ratio=":
                                    bucket.population_ratio = float(save_lines[i][len("\t\t\t\t\t\tpopulation_ratio="):-1])
                                elif save_lines[i][:len("\t\t\t\t\t\tproduced=")] == "\t\t\t\t\t\tproduced=":
                                    bucket.produced = float(save_lines[i][len("\t\t\t\t\t\tproduced="):-1])
                                i += 1
                        i += 1

    # checks if a country is elligible to be added to the world before adding it
    def add_country(self, new_country):
        can_add = True
        for country in countries:
            if new_country.number == country.number:
                can_add = False
                break
        if not can_add:
            countries.append(new_country)
        return can_add
    
    # checks if a location is elligible to be added before doing so
    def add_location(self, location):
        can_add = (Type(location) == Location)
        for sLocation in self.locations():
            if sLocation.number == location.number:
                can_add = False

        if can_add:
            Locations.append(location)
        
        return can_add
    
    # adds the GDP of the world as a whole
    def GDP(self, whitelist=countries):
        GDP = 0

        if type(whitelist[0]) == int:
            whitelist = get_country_from_number(whitelist)

        for country in whitelists:
            GDP += country.GDP()
        return GDP
    
    # gives the GDP of every country in the world (independantly)
    def country_GDPs(self):
        GDP_dict = {}
        for country in self.countries:
            GDP_dict[country.number] = country.GDP
        return GDP_dict
    
    # finds the GDP per capita of the world as a whole
    def GDP_per_capita(self, from_where="country"):
        world_GDP = 0
        world_population = 0
        for country in self.countries:
            world_GDP += country.GDP()
            world_population += country.population
        if world_population == 0:
            return 0
        else:
            return world_GDP/world_population
        
    # gives the GDP per capita of every country in the world (independantly)
    def country_GDP_per_capitas(self, from_locations=False, whitelist = countries):
        GDP_per_capita_dict = {}

        # added handeling for inputting country numbers
        if type(whitelist) == int or type(whitelist[1]) == int:
            whitelist = get_country_from_number(whitelist)

        for country in whitelist:
            GDP_per_capita_dict[country.number] = country.GDP_per_capita(from_locations)
        return GDP_per_capita_dict

    # creates a plot of historical tax bases
    # allows you to filter by specific countries, if so desired
    def graph_historical_GDP(self, country_filter=None, savefile=None):

        # basic work in defining my matplotlib plot explicitly
        fig, ax = plt.subplots()

        # if a filter is defined, function only displays countries in the filter
        if country_filter == None:
            for country in self.countries:
                ax.plot(country.historical_tax_base)
        else:
            for country in self.countries:
                if country.number in country_filter:
                    ax.plot(country.historical_tax_base, label=country.name)

        # makes it look a bit better
        ax.set_title("Historical tax base data")
        ax.legend()
        
        #fig.show() # just closes itself, idk why
        if savefile != None:
            fig.savefig(savefile)


    # creates a plot of historical pops
    # allows you to filter by specific countries, if so desired
    def graph_historical_population(self, country_filter=None, savefile=None):

        # basic work in defining my matplotlib plot explicitly
        fig, ax = plt.subplots()

        # if a filter is defined, function only displays countries in the filter
        if country_filter == None:
            for country in self.countries:
                ax.plot(country.historical_population)
        else:
            for country in self.countries:
                if country.number in country_filter:
                    ax.plot(country.historical_population, label=country.name)

        # makes it look a bit better
        ax.set_title("Historical population data")
        ax.legend()
        
        #fig.show() # just closes itself, idk why
        if savefile != None:
            fig.savefig(savefile)
    
    # creates a plot of historical GDP per capita
    # allows you to filter by specific countries, if so desired
    def graph_historical_GDP_per_capita(self, country_filter=None, savefile=None):

        # basic work in defining my matplotlib plot explicitly
        fig, ax = plt.subplots()

        # if a filter is defined, function only displays countries in the filter
        if country_filter == None:
            for country in self.countries:
                ax.plot(country.historical_GDP_per_capita())
        else:
            for country in self.countries:
                if country.number in country_filter and country.number != 0:
                    ax.plot(country.historical_GDP_per_capita(), label=country.name)
        
        # adds GDP per capita of the world as a whole
        ax.plot(self.historic_world_gdp_per_capita(), label="World")

        # makes it look a bit better
        ax.set_title("Historical tax base per 1000 people")
        ax.set_ylabel("GDP per 1000 people")
        ax.set_xlabel("Time step")
        ax.legend(loc="upper left")
        ax.set_ylim([0, None])
        #ax.set_yscale("log") # I think I'll make this a setting later
        
        #fig.show() # just closes itself, idk why
        if savefile != None:
            fig.savefig(savefile)

    # writes country data to CSV file
    # ignores data that is itself a list
    def write_countries_to_CSV(self, location, whitelist=countries):
        output = open(location, "w", encoding="utf-8")

        # writes a header line
        output.write(f"{self.countries[-1].CSV_order()}\n")

        # cycles through each country and prints
        for country in whitelist:
            output.write(f"{country.CSV_line()}\n")
        
        output.close()

    # finds historic world gdp
    def historic_gdp(self):
        output = self.countries[3].historical_tax_base
        for country in self.countries[4:]:
            for i in range(len(country.historical_tax_base)):
                if i < len(output):
                    output[i] += country.historical_tax_base[i]
                else:
                    break
        return output
    
    # finds historic world population
    def historic_population(self):
        output = self.countries[3].historical_population
        for country in self.countries[4:]:
            for i in range(len(output)):
                if i < len(country.historical_population):
                    output[i] += country.historical_population[i]
                else:
                    break
        return output
    
    # finds historic world gdp per capita
    def historic_gdp_per_capita(self):
        pop = self.historic_world_population()
        gdp = self.historic_world_gdp()
        return [gdp[i]/pop[i] for i in range(len(gdp))]

    # creates a historical world GDP graph
    def graph_historical_world_GDP(self, savefile=None, show=False):

        # creates plot for matplotlib
        fig, ax = plt.subplots()

        #adds data to plot
        ax.plot(historic_world_GDP())

        # formatting
        ax.set_title("World GDP over time")
        ax.set_title("Time series", loc="bottom")
        ax.set_title("Total income", loc="left")

        # saves to file
        if savefile != None:
            fig.savefig(savefile)
        
        # displays graph
        if show:
            fig.show()

    # creates a historical world population 
    def graph_historical_world_population(self, savefile=None, show=False):
       
        # creates plot for matplotlib
        fig, ax = plt.subplots()

        #adds data to plot
        ax.plot(historic_world_population())

        # formatting
        ax.set_title("World populations over time")
        ax.set_title("Time series", loc="bottom")
        ax.set_title("Total population", loc="left")

        # saves to file
        if savefile != None:
            fig.savefig(savefile) 
        
        # displays graph
        if show:
            fig.show()

    # creates a historical world GDP per capita graph
    # creates a historical world population 
    def graph_historical_world_GDP_per_capita(self, savefile=None, show=False):
       
        # creates plot for matplotlib
        fig, ax = plt.subplots()

        #adds data to plot
        ax.plot(historic_world_population())

        # formatting
        ax.set_title("World tax base per capita over time")
        ax.set_title("Time series", loc="bottom")
        ax.set_title("World tax base per capita", loc="left")

        # saves to file
        if savefile != None:
            fig.savefig(savefile) 
        
        # displays graph
        if show:
            fig.show()
        
    # checks if a player has already been added to this savefile
    # and returns the location within the list if so
    def find_player(self, player):
        location = -1           # returns -1 if player isn't there
        if type(player) == str: # allows the input to be either a string or Player object
            for i in range(len(self.players)):
                if self.players[i].name == player:
                    location = i
                    break
        
        elif type(player) == Player:
            for i in range(len(self.players)):
                if self.players[i].name == player.name:
                    location = i
                    break
        return location

    # finds if a country has already been added
    # and returns the location within the list if so
    def find_country(self, country):
        location = -1           # returns -1 if country isn't there
        if type(country) == int: # allows the input to be either a string or Player object
            for i in range(len(self.countries)):
                if self.countries[i].number == country:
                    location = i
                    break
        elif type(country) == str:
            for i in range(len(self.countries)):
                if self.countries[i].number == int(country):
                    location = i
                    break
        elif type(country) == Country:
            for i in range(len(self.countries)):
                if self.countries[i].number == country.number:
                    location = i
                    break
        else:
            print("broken")
        return location
    
    # returns a list of all the countries played by players
    def list_player_countries(self):
        output = []
        for player in self.players:
            for country in player.countries_played:
                if (not country in output) and (not country.number==0):
                    output.append(country)
        return output
    
    # converts list of country numbers into a list of countries
    def get_country_from_number(self, list):
        output = []

        # so that a singlular value can be inputted and converted
        if type(list) == int: 
            list = [list]
        
        # checks for each country in each country number
        for country in self.countries:
            if country.number in list:
                output.append(country)
        return output
    
    # returns a list of countries based off a function that evaluates whether to keep it
    # and a function that determines how it's sorted
    def list_countries(self, allow_function=lambda x: True, sort_function=lambda x: x.number, ascending=False):
        output = []
        for country in self.countries:
            if allow_function(country):
                output.append(country)
        
        # prevents possible error if all countries are filtered out
        if len(output) == 0:
            return [self.countries[0]]
        output.sort(key=sort_function, reverse=ascending)
        return output
