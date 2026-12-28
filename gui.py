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
        self.labels : list[tkinter.Label] = []
        self.nextButton = None

    def RunTkinter(self):
        '''Initialises the geometry of tkinter screen and runs it'''
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.title("QUICK SORT DEMONSTRATION")
        self.root.mainloop()

    def DrawArrayOnScreen(self, firstTime):
        if firstTime:
            self.frame = tkinter.Frame(self.root)
            self.frame.pack(expand=True)

            for idx, val in enumerate(self.array):
                label = tkinter.Label(
                    self.frame,
                    text=str(val),
                    font=("Arial", 20),
                    width=4,
                    height=2,
                    bg="white",
                    relief="solid"
                )

                label.grid(row=0, column=idx, padx=3)
                self.labels.append(label)

        else:
            for idx, val in enumerate(self.array):
                self.labels[idx].config(text=str(val))

    def DrawTextLabel(self, firstTime, newText=None):
        '''Initialises the text box which gives instructions, below the array'''
        if firstTime:
            self.textBox = tkinter.Label(
                self.root,
                text = "Welcome to QuickSort!",
                font = ("Arial", 16),
                bg = "light grey",
                fg = "black",
                width = 40,
                height = 5
            )
            self.textBox.pack(pady = 20)
        else:
            if newText is not None:
                self.textBox.config(text = newText)
            else:
                raise UndefinedError("Trying to write no text to text box.")

    def DrawNextButton(self):
        '''The routine used to draw the button which runs the user through the program. Also implements its functionality'''
        self.nextButton = tkinter.Button(
            self.root,
            text = "NEXT",
            font = "Arial",
            bg = "White", 
            command = self.CallNextTask
            )
        self.nextButton.pack(pady = 10)

    def AssignAndDrawPointers(self):
        '''A function to create pivot pointer, left pointer and right pointer. The pivot pointer is always the first element'''
        pivot, left, right = 0, 1, -1
        if len(self.labels) == 0:
            raise UndefinedError("You are trying to assign pointers to an array that has not yet been defined yet.")
        else:
            self.labels[pivot].config(bg = "green")
            self.labels[left].config(bg = "orange")
            self.labels[right].config(bg = "cyan")
        self.DrawArrayOnScreen(False)

    def CallNextTask(self):
        '''Called when self.nextButton is pressed. Calls the next instruction in the quick sort routine.'''