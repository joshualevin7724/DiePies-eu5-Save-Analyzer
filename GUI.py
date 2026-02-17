# python's GUI class (tkinter)
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

# MS Windows stuff
from ctypes import windll
import sys

# custom classes
from SaveFile import SaveFile
from Displays import *
from Country import Country
import lists

class GUI():
    # variables
    curr = None # current thing being displayed in the right pane

    save_file = "" # location of the save file being analyzed
    schtuff = [] # list of things I put in a frame. So that I can manually take out the garbage

    earth = None # savefile object

    def __init__(self):
        # script
        self.save_file = ""
        # creates self.window
        windll.shell32.SetCurrentProcessExplicitAppUserModelID("DiePie.Eu5SaveAnalyzer")
        self.win = tk.Tk()
        self.win.title("DiePie's eu5 save analyzer")
        try: # so it doesn't break on someone else's computer
            self.win.iconbitmap("C:\\Program Files (x86)\\Steam\\steam\\games\\9892e9cfeb0e3c4693069bfabfd10b5a59f38e3a.ico")
        except: pass
        self.win.maxsize(int(self.win.winfo_screenwidth()), int(self.win.winfo_screenheight()))
        self.win.geometry("900x600")

        # creates a pane object within the self.window
        self.split = tk.PanedWindow(self.win, orient=tk.HORIZONTAL)
        # I'm actually using a frame because the pane was causing me too much trouble
        #self.split = ttk.Frame(self.win)
        
        # creates frames for the left and
        # places frames within the pane
        self.navigation_bar = ttk.Frame(self.split)
        self.split.add(self.navigation_bar)
        self.navigation_bar.config(width=100)
        self.navigation_bar.pack_propagate(False)

        # creates a set of buttons for the left frame (navigation bar)
        home_button = ttk.Button(self.navigation_bar, text="Home", command=self.home_command)
        home_button.pack(side="top", padx=5, pady=5)
        countries_button = ttk.Button(self.navigation_bar, text="Countries", command=self.countries_table_command)
        countries_button.pack(side="top", padx=5, pady=5)
        country_button = ttk.Button(self.navigation_bar, text="Countries", command=self.country_info_button)
        country_button.pack(side="top", padx=5, pady=5)
        locations_button = ttk.Button(self.navigation_bar, text="Locations", command=self.locations_table_command)
        locations_button.pack(side="top", padx=5, pady=5)
        world_button = ttk.Button(self.navigation_bar, text="World", command=self.world_command)
        world_button.pack(side="top", padx=5, pady=5)
        #graphs_button = ttk.Button(self.navigation_bar, text="Graphs", command=self.country_graph_command)
        #graphs_button.pack(side="top", padx=5, pady=5)
        map_button = ttk.Button(self.navigation_bar, text="Map (maybe)", command=self.buttonPress)
        map_button.pack(side="top", padx=5, pady=5)
        settings_button = ttk.Button(self.navigation_bar, text="Settings", command=self.buttonPress)
        settings_button.pack(side="bottom", padx=5, pady=5)
        #sort_button = ttk.Button(self.navigation_bar, text="Sort", command=self.buttonPress)
        #sort_button.pack(side="bottom", padx=5, pady=5)

        #packs all that together
        #self.navigation_bar.pack(side="left", fill="y")

        # creates the default frame for the right pane
        self.holder_frame = ttk.Frame(self.split)
        #self.holder_frame.pack(expand=True, fill=tk.BOTH)
        self.split.add(self.holder_frame)

        ''' text at bottom of screen
        self.doorway = ttk.Label(self.holder_frame, text="hello my name is markiplier")
        self.doorway.pack(side="bottom")'''

        # makes the window usable at this stage
        # packs everything
        self.split.pack(fill=tk.BOTH, expand=True)

        # makes sure everything is closed on closing
        self.win.protocol("WM_DELETE_WINDOW", self.on_closing)

        # creates a pane to show save info in
        self.schtuff.append(LoadPane(self.holder_frame, self))

        # activates the actual program
        self.win.mainloop()


    # functions
 
    # clears current selection in main pane
    def clear_curr(self):
        #self.holder_frame.remove(self.curr)
        if self.curr is not None:
            self.curr.destroy()
        self.curr = None
        #self.win.after(0, lambda: self.split.sashpos(0, 100))
        self.schtuff = []


    # buttons
    # default button press function
    def buttonPress(self):
        print("I do nothing :3")
        for loc in self.earth.locations:
            for buk in loc.population_buckets:
                print(f"{buk.type}|{buk.population_ratio}")

    # puts the country table into the right pane
    def countries_table_command(self):
        # only allows the button to do something if a save has been loaded
        if self.save_file != "":
            # removes current selection
            #self.winsize = (self.win.winfo_width(), self.win.winfo_height())
            self.clear_curr()
            #self.win.geometry(f"{self.winsize[0]}x{self.winsize[1]}")

            # creates notebook to hold all elements
            self.curr = ttk.Notebook(self.holder_frame)

            # creates all the panels for the tables
            self.schtuff.append(Table(self.curr, lists.cgh, self.earth.list_player_countries(), "General"))
            self.schtuff.append(Table(self.curr, lists.ceh, self.earth.list_player_countries(), "Econometrics"))
            self.schtuff.append(Table(self.curr, lists.cmh, self.earth.list_player_countries(), "Mil Stats"))

            # creates all the panels for the graphs
            self.schtuff.append(Graph(self.curr, self.earth.list_player_countries(), "historical_tax_base", "Possible Tax Over Time"))
            self.schtuff.append(Graph(self.curr, self.earth.list_player_countries(), "historical_population", "Population Over Time"))
            self.schtuff.append(Graph(self.curr, self.earth.list_player_countries(), Country.historical_GDP_per_capita, "GDP per 1000 People Over Time"))

            self.curr.pack(fill=tk.BOTH, expand=True)
            
            #self.split.sashpos(0, 100)
        else: self.buttonPress()

    # no longer being used
    # puts the country graph into the right pane
    '''def country_graph_command(self):

        # only allows the button to do something if a save has been loaded
        if self.loaded_save_file:
            # removes current selection
            self.clear_curr()

            # creates all the panels for the graphs
            self.curr.append(Graph(self.pane, self.earth.list_player_countries(), "historical_tax_base", self.earth, "Possible Tax Over Time"))
            self.pane.add(self.curr[-1].table, text="Possible Tax Over Time")
            self.curr.append(Graph(self.pane, self.earth.list_player_countries(), "historical_population", self.earth, "Population Over Time"))
            self.pane.add(self.curr[-1].table, text="Population Over Time")
            self.curr.append(Graph(self.pane, self.earth.list_player_countries(), Country.historical_GDP_per_capita, self.earth, "GDP per 1000 People Over Time"))
            self.pane.add(self.curr[-1].table, text="GDP per 1000 People Over Time")
        else: self.buttonPress()'''

    # creates a home screen to display in the right pane of the mod
    def home_command(self):
        # only allows the button to do something if a save has been loaded
        if self.save_file != "":
            # removes current selection
            self.clear_curr()

            # creates an object that handles all the home stuff
            self.schtuff.append(Home(self.holder_frame))
            self.curr = self.schtuff[-1].frame
            self.curr.pack(fill=tk.BOTH, expand=True)

            # prevents it from taking over the sidebar
            self.navigation_bar.config(width=180)
            #self.split.sashpos(0, 100)
            
        else: self.buttonPress()
    
    # puts the world graphs into the right pane
    def world_command(self):
        # only allows the button to do something if a save has been loaded
        if self.save_file != "":
            # removes current selection
            self.clear_curr()  

            # creates notebook to hold all elements
            self.curr = ttk.Notebook(self.holder_frame)

            # creates all the panels for the world
            self.schtuff.append(Graph(self.curr, [self.earth], SaveFile.historic_gdp, "World GDP Over Time"))
            self.schtuff.append(Graph(self.curr, [self.earth], SaveFile.historic_population, "World Population Over Time"))
            self.schtuff.append(Graph(self.curr, [self.earth], SaveFile.historic_gdp_per_capita, "World GDP per 1000 people, Over Time"))

            self.curr.pack(fill=tk.BOTH, expand=True)
        else: self.buttonPress()
    '''
    # lets user choose a file to get save data from
    def choose_file(self):
        # triggers file dialog box and saves it for later use
        self.save_file = fd.askopenfilename(
            title="Select a EU5 Save File",
            initialdir="C:\\Users\\Josh\\Downloads",
            filetypes=(("EU5 Save Files", "*.eu5"), ("All Files", "*.*"))
        )

        # finishes setup
        # deletes the (temporary) loading window
        self.clear_curr()

        # creates a save to draw data from
        self.earth = SaveFile(self.save_file)
        self.loaded_save_file = True
        
        # adds the default tables to the right pane to start
        self.home_command()'''
    
    # table of location data
    def locations_table_command(self):
        # only allows the button to do something if a save has been loaded
        if self.save_file != "":
            # removes current selection
            self.clear_curr()

            # creates notebook to hold all elements
            self.curr = ttk.Notebook(self.holder_frame)

            # creates all the panels for the world
            self.schtuff.append(Table(self.curr, lists.lgh, self.earth.locations, "General"))

            self.curr.pack(fill=tk.BOTH, expand=True)
        else: self.buttonPress()
    
    # country
    def country_info_button(self):
        # only allows the button to do something if a save has been loaded
        if self.save_file != "":
            # removes current selection
            self.clear_curr()

            #creates a frame to hold everything
            self.curr = ttk.Frame(self.holder_frame)

            # creates everything in the frame
            self.schtuff.append()

        else: self.buttonPress()
    
    # makes sure the window is closes itself properly
    def on_closing(self):
        plt.close("all")
        self.win.destroy()
        sys.exit()