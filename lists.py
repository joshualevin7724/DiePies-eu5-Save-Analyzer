# lists of things I want to type out long

from Country import Country
from SaveFile import SaveFile
from Location import Location

# class for table values
class Column():
    name = "NONE"
    attribute = "NONE" # can be an attribute or function call

    modify_function = None # function to modify the value before display, if applicable
    width = 100

    def __init__(self, name="NONE", attribute="NONE", modify_function=None, width=100):
        self.name = name
        if attribute == "NONE":
            self.attribute = name
        else: self.attribute = attribute
        self.modify_function = modify_function
        self.width = width
    
    

# list of values in country general table
cgh = [
    Column("Name", "name"),
    Column("Population", "population", lambda x: f"{int(x*1000):,}"),
    Column("Possible Tax", "possible_tax", lambda x: f"{x:,.2f}"),
    Column("Tax Per 1000 People", Country.GDP_per_capita, lambda x: f"{x:,.3f}"),
    Column("Max Manpower", "max_manpower", lambda x: f"{int(x*1000):,}"),
    Column("Monthly Manpower", "monthly_manpower", lambda x: f"{int(x*1000):,}"),
    Column("Great Power Ranking", "great_power_rank"),
    Column("Admin Score", "adm_score"),
    Column("Military Score", "mil_score"),
    Column("Diplomatic Score", "dip_score"),
    Column("Crown Power", "crown_estate")
]

# list of values in the country economy table
ceh = [
    Column("Name", "name"),
    Column("Population", "population", lambda x: f"{int(x*1000):,}"),
    Column("Possible Tax", "possible_tax", lambda x: f"{x:,.3f}"),
    Column("GDP per 1000 people", Country.GDP_per_capita, lambda x: f"{x:,.4f}"),
    Column("GDP per Capita Growth Rate", Country.estimate_compounded_growth_rate, lambda x: f"{x:,.4f}"),
    Column("Income", "estimated_monthly_income", lambda x: f"{x:,.3f}"),
    Column("Income per 1000 People", Country.income_per_capita, lambda x: f"{x:,.3f}"),
    Column("Total Produced", "total_produced", lambda x: f"{x:,.3f}"),
    Column("Trade Income", "monthly_trade_balance"),
    Column("Trade Value", "monthly_trade_value")
]

# list of values in the country military table
cmh = [
    Column("Name", "name"),
    Column("GP Rank", "great_power_rank"),
    Column("Max Manpower", "max_manpower", lambda x: f"{int(x*1000):,}"),
    Column("Monthly Manpower", "monthly_manpower", lambda x: f"{int(x*1000):,}"),
    Column("Max Sailors", "max_sailors", lambda x: f"{int(x*1000):,}"),
    Column("Monthly Sailors", "monthly_sailors", lambda x: f"{int(x*1000):,}")
]

# list of location info
lgh = [
    Column("Name", "name"),
    #Column("Num", "number"),
    Column("Possible Tax", "possible_tax"),
    Column("Population", Location.get_population),
    Column("GDP Per 1000 people", Location.get_GDP_per_capita),
    Column("Owner", Location.get_owner_name),
    Column("Rank", "rank"),
    Column("R.G.O.", "raw_material"),
    Column("Prosperity", "prosperity"),
    Column("Development", "development"),
    Column("Control", "control"),
    Column("Proximity", "proximity", lambda x: f"{x/100}")
]