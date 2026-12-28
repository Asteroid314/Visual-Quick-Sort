from quicksort import *
import tkinter
from errors import *

class Gui:
    def __init__(self, array : list, width : str = '500', height : str = '500'):
        #Array
        self.array = array
        
        #Screen geometry variables
        self.width = width
        self.height = height
        
        #Tkinter based GUI variables
        self.root = tkinter.Tk()
        self.textBox = None #this is needed so that you can write each instruction to the text box
        self.labels : list[tkinter.Label] = []
        self.buttonsArray = []
        
        #Quick Sort variables
        self.partitionGeneration, self.quicksortGeneration = None, None
        self.pivot, self.left, self.right = 0, 1, -1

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

    def DrawButton(self, txt : str, functionToCall):
        '''The routine used to draw the buttons which run them through quicksort tutorial and partitioning tutorial. It is only meant for these use cases.'''
        self.buttonsArray.append(tkinter.Button(
            self.root,
            text = txt,
            font = "Arial",
            bg = "White", 
            command = functionToCall
            ).pack(pady = 10))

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

    def PerformPartitionTutorial(self):
        '''Called when partition tutorial pressed. Undergoes the tutorial for how partitions work.'''
        if self.partitionGeneration is None:
            self.partitionGeneration = Partition(self.array, True) #we do want steps for this as it is part of the tutorial
        self.DrawTextLabel(False, next(self.partitionGeneration))
        
    def PerformQuicksortTutorial(self):
        '''Called when self.nextButton is pressed. Undergoes the tutorial for how quickSort works 
        without manually performing the partitioning tutorial repeatedly'''
        if self.quicksortGeneration is None:
            self.quicksortGeneration = QuickSort(self.array, True)
        self.DrawTextLabel(False, next(self.quicksortGeneration))
        
    def MoveElementAndPointers(self, start, end):
        '''This is useful for moving an element in an array whilst retaining the pointer on that element.'''