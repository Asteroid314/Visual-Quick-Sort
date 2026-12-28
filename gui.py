from quicksort import QuickSort
import tkinter
from errors import *

class Gui:
    def __init__(self, array : list, width : str = '500', height : str = '500'):
        self.width = width
        self.height = height
        self.step = 0
        self.root = tkinter.Tk()
        self.array = array
        self.textBox = None #this is needed so that you can write each instruction to the text box

    def RunTkinter(self):
        '''Initialises the geometry of tkinter screen and runs it'''
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.mainloop()

    def DrawArrayOnScreen(self):
        frame = tkinter.Frame(self.root)
        frame.pack(expand=True)

        for idx, val in enumerate(self.array):
            label = tkinter.Label(
                frame,
                text = str(val),
                font = ("Arial", 20),
                width = 4,
                height = 2,
                bg = "lightblue",
                relief = "solid"
            )
            label.grid(row = 0, column = idx, padx = 3)

    def InitialiseTextLabel(self):
        '''Initialises the text box which gives instructions, below the array'''
        self.textBox = tkinter.Label(
            self.root,
            text = "Welcome to QuickSort!",
            font = ("Arial", 16),
            bg = "lightgrey",
            fg = "black",
            width = 40,
            height = 5
        )

        self.textBox.pack(pady = 20)

    def WriteToTextLabel(self, newText):
        '''Writes to text label. Self.textBox must be initialised for this to happen'''
        if self.textBox == None:
            raise UndefinedError("You are trying to write to the text label before actually initialising it!")
        else:
            self.textBox.config(text = newText)
