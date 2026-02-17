# file created to make panels to display in the GUI

# graphics related imports
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import filedialog as fd

import matplotlib.pyplot as plt
import random

# Implement the default Matplotlib key bindings.
from matplotlib.backend_bases import key_press_handler
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,
                                               NavigationToolbar2Tk)
from matplotlib.figure import Figure

# import classes I make
from SaveFile import SaveFile


# makes a graph of data pulled from a list of objects
# to display within the right pane of the GUI
class Graph():
    # variables
    frame = "" # notebook for the frame
    objects = [] # list of country, location, etc. objects
    save_file = "" # save_file object (not used as of now)
    table = "" # Table object the graph is in in the notebook

    def __init__(self, frame, objects, attribute, graph_name="DUMMY"):
        # pane to put the frame for the table within
        self.pane = frame

        # creates the actual graph itself
        fig, ax = plt.subplots()

        if isinstance(attribute, str): # checks if it's actually an attribute
            for ob in objects:
                ax.plot(getattr(ob, attribute), label=ob.name)
        else: # assumes it's a function otherwise
            for ob in objects:
                ax.plot(attribute(ob), label=ob.name)

        ax.legend()
        ax.set_title(graph_name)
        ax.set_xlabel("Time")
        
        # creates a frame to wrap the canvas
        self.frame = ttk.Frame(self.pane)
        #self.table.pack(side=tk.TOP, fill=tk.BOTH, expand=1)
        self.pane.add(self.frame, text=graph_name)

        # connects the first graph to the GUI
        canvas = FigureCanvasTkAgg(fig, master=self.frame)  # A tk.DrawingArea.
        canvas.draw()

        canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

# makes a table of data pulled from a list of objects
# to display within the right pane of the GUI
class Table():
    # overloaded variables
    column_objects = [] # list of charactartistics the table will display
    objects = [] # list of country, location, etc. objects
    save_data = "" # save_file object
    frame = "" # Frame object
    table = "" # Treeview object that is the table

    curr_sorted = "" # column that is currently sorted
    sorted_ascending = False # whether the column is sorted low -> high

    # object creation idk what this is called
    def __init__(self, frame, column_objects, objects, table_name="DUMMY"):
        # saves variable data to this object
        self.column_objects = column_objects
        self.objects = objects

        self.curr_sorted = self.column_objects[0]
        self.sorted_ascending = False

        # pane to put the frame for the table within
        self.pane = frame

        # Creates a frame to wrap the table, scrollbar, etc.
        self.frame = ttk.Frame(self.pane)
        self.pane.add(self.frame, text=table_name)

        # creates the actual table itself
        self.table = ttk.Treeview(self.frame, columns=[n.name for n in column_objects[1:]])

        # creates column headers
        self.table.heading("#0", text=column_objects[0].name, command=lambda c=column_objects[0].attribute: self.sort_data(c))
        self.table.column("#0", width=column_objects[0].width)
        for col in column_objects[1:]:
            self.table.heading(col.name, text=col.name, command=lambda c=col.attribute: self.sort_data(c))
            self.table.column(col.name, width=col.width, anchor="e")
        
        # populates the table with data
        self.sort_data("name")
    
        # binds that scroll bar to the table
        table_yscrollbar = ttk.Scrollbar(self.frame, orient=tk.VERTICAL, command=self.table.yview)
        self.table["yscrollcommand"] = table_yscrollbar.set

        # pack the scrollbar and table
        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        table_yscrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # clears and re-adds the data in the table based on a charactaristic
    def sort_data(self, attt):
        # clear old data
        for child in self.table.get_children():
            self.table.delete(child)
        
        # figures out whether the column should reverse it's sort
        if attt == self.curr_sorted:
            self.sorted_ascending = not self.sorted_ascending
        else: # defaults to moving from largest to lowest
            self.sorted_ascending = False
            self.curr_sorted = attt

        # gets the objects in order of the sorted charactaristic
        sorted_list = []
        if isinstance(attt, str):  # handles attribute vs functions
            sorted_list = self.list_objects(self.objects, allow_function=lambda x: True, sort_function=lambda x: getattr(x, attt), ascending=self.sorted_ascending)
        elif isinstance(attt, type(Table.sort_data)):
            sorted_list = self.list_objects(self.objects, allow_function=lambda x: True, sort_function=lambda x: attt(x), ascending=self.sorted_ascending)

        # iterates through said objects
        for object in sorted_list:
            vals = [getattr(object, self.column_objects[0].attribute) if isinstance(self.column_objects[0].attribute, str) else self.column_objects[0].attribute(object)]
            for i in range(1, len(self.column_objects)):

                # pulls data regardless of whether a function or attribute was passed
                char = ""
                if isinstance(self.column_objects[i].attribute, str): # handles attribute vs functions
                    char = getattr(object, self.column_objects[i].attribute)
                elif isinstance(self.column_objects[i].attribute, type(Table.sort_data)):
                    char = self.column_objects[i].attribute(object)
                else:
                    vals.append("missing")

                # runs whatever modification function was passed, if one was passed
                if self.column_objects[i].modify_function != None:
                    vals.append(self.column_objects[i].modify_function(char))
                else: vals.append(char)

            # throws the line into the table
            self.table.insert("", "end", text=vals[0], values=vals[1:])
    
    # filters and sorts objects in an inserted list
    # uses inputted functions to determine criteria
    def list_objects(self, objects, allow_function=lambda x: True, sort_function=lambda x: x.number, ascending=False):
        output = []
        for ob in self.objects:
            if allow_function(ob):
                output.append(ob)
        
        # prevents possible error if all countries are filtered out
        if len(output) == 0:
            return [self.objects[0]]
        output.sort(key=sort_function, reverse=ascending)
        return output


# creates a starting graphic to display on load-up
class Home():
    frame = None # Frame object

    def __init__(self, frame):
        # pane to put the frame for the table within
        self.pane = frame

        self.frame = ttk.Frame(self.pane)
        self.frame.pack(fill=tk.BOTH, expand=True)
        # creates the UI I want to see
        # creates title
        title = ttk.Label(self.frame, text="DiePie's EU5 Save Analyzer", font=("Arial", 40))
        title.pack(padx=30, pady=30)

        # throws a relevent picture in below it
        self.image = Image.open("C:\\Users\\Josh\\Pictures\\ULM.png")
        self.image = ImageTk.PhotoImage(self.image.resize((600, 300)))
        ttk.Label(self.frame, image=self.image).pack()

        # adds credits
        credits = ttk.Label(self.frame, text="Coded by DiePie", font=("Arial", 10), anchor="center")
        credits.pack(padx=30, pady=30)
        credits1 = ttk.Label(self.frame, text="With help from members of PennMP, namely Pancakes", font=("Arial", 10), anchor="center")
        credits1.pack(padx=0, pady=0)
        credits2 = ttk.Label(self.frame, text="msg me @diepie7724 on Discord, or Steam or w/e", font=("Arial", 10), anchor="center")
        credits2.pack(padx=0, pady=0)
    
class LoadPane():
    frame = None
    
    def __init__(self, frame, GUI):

        # saves a reference to GUI so I don't have to pass it
        self.GUI = GUI
        self.pane = frame

        # creates a frame to place everything here within
        self.GUI.curr = ttk.Frame(frame)
        self.frame = self.GUI.curr

        # UI stuff
        # creates title
        self.title = ttk.Label(self.frame, text="DiePie's EU5 Save Analyzer", font=("Arial", 40))
        self.title.pack(padx=30, pady=20)

        try:
            # throws a relevent picture in below it
            self.image = Image.open("C:\\Users\\Josh\\Pictures\\ULM.png")
            self.image = ImageTk.PhotoImage(self.image.resize((600, 300)))
            ttk.Label(self.frame, image=self.image).pack()
        except:
            pass

        # clicking opens the menu to choose a file
        self.load_button = ttk.Button(self.frame, text="Load Save File", command=self.choose_file)
        self.load_button.pack(padx=100, pady=10)

        # loading bar
        # probably won't get around to making this work
        self.progress_bar = ttk.Progressbar(self.frame, orient="horizontal", mode="determinate", length="750")
        self.progress_bar.pack()
        
        # adds credits
        credits = ttk.Label(self.frame, text="Coded by DiePie", font=("Arial", 10), anchor="center")
        credits.pack(padx=30, pady=30)
        credits1 = ttk.Label(self.frame, text="With help from members of PennMP, namely Pancakes", font=("Arial", 10), anchor="center")
        credits1.pack(padx=0, pady=0)
        credits2 = ttk.Label(self.frame, text="msg me @diepie7724 on Discord, or Steam or w/e", font=("Arial", 10), anchor="center")
        credits2.pack(padx=0, pady=0)

        # packs it all together
        self.frame.pack(fill=tk.BOTH, expand=True)
        
    # lets user choose a file to get save data from
    def choose_file(self):
        # triggers file dialog box and saves it for later use
        self.GUI.save_file = fd.askopenfilename(
            title="Select a EU5 Save File",
            initialdir="C:\\Users\\Josh\\Downloads",
            filetypes=(("EU5 Save Files", "*.eu5"), ("All Files", "*.*"))
        )

        # finishes setup
        # deletes the (temporary) loading window
        self.GUI.clear_curr()

        # starts the progressbar (has nothing to do with actual progress)
        self.start_progress_bar()

        # creates a save to draw data from
        self.GUI.earth = SaveFile(self.GUI.save_file)
        
        # adds the default tables to the right pane to start
        self.GUI.home_command()
    
    # controls how the progress bar progresses
    def start_progress_bar(self):
        #self.progress_bar["value"] = random.randint(0, 100)
        pass

class hahah():
    pass