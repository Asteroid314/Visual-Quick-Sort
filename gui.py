from quicksort import *
import tkinter
from errors import *

class Pointer:
    def __init__(self, colour : str, idx : int, array : list):
        self.colour = colour
        self.idx = idx
        self.array : list[tkinter.Label] = array
        self.defaultColour = "White" #colour of default elements in the array
        
    def InitialisePointer(self):
        if self.idx >= len(self.array):
            raise IndexError("The index set for this pointer is greater than the length of the array")
        else:
            self.array[self.idx].config(bg = self.colour)
            
    def RefreshPointer(self):
        '''Refreshses the pointer to make sure overlaps do not later cause the pointer to disappear. Should be called whenever
        anything relating to the pointers is ran'''
        self.array[self.idx].config(bg = self.colour)
    
    def MovePointer(self, newIdx):
        if type(newIdx) != int:
            raise TypeError("newIdx must be of type integer")
        elif newIdx >= len(self.array):
            raise IndexError(f"Trying to move the pointer to an index that does not exist in the array: {newIdx}")
        else:
            if self.idx == newIdx: return True
            else:
                self.array[self.idx].config(bg = self.defaultColour)
                self.idx = newIdx
                self.array[self.idx].config(bg = self.colour)
        return True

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
        self.quickSortInstance = QuickSort(self.array, 0, 1, len(self.array) - 1)
        self.partitionInstructions, self.quickSortInstructions = None, None
        self.pivotPointer, self.leftPointer, self.rightPointer = None, None, None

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

    def InitialisePointers(self):
        '''A function to create pivot pointer, left pointer and right pointer. The pivot pointer is always the first element'''
        self.pivotPointer = Pointer("Red", 0, self.labels)
        self.leftPointer = Pointer("Green", 1, self.labels)
        self.rightPointer = Pointer("Cyan", len(self.labels) - 1, self.labels)
        
        self.pivotPointer.InitialisePointer()
        self.leftPointer.InitialisePointer()
        self.rightPointer.InitialisePointer()

    def PerformPartitionTutorial(self):
        '''Called when partition tutorial pressed. Undergoes the tutorial for how partitioning from the pivot works.'''
        if self.partitionInstructions is None:
            self.partitionInstructions = self.quickSortInstance.Partition(True) #we do want steps for this as it is part of the tutorial
        self.DrawTextLabel(False, next(self.partitionInstructions))
        self.ReceiveQuickSortData()
        
    def PerformQuicksortTutorial(self):
        '''Called when self.nextButton is pressed. Undergoes the tutorial for how quickSort works 
        without manually performing the partitioning tutorial repeatedly'''
        if self.quickSortInstructions is None:
            self.quickSortInstructions = self.quickSortInstance.QuickSort(True)
        self.DrawTextLabel(False, next(self.quickSortInstructions))
        
    def ReceiveQuickSortData(self):
        '''This function grabs the values of pointers and the state of the array at each generation of the quick sort or partitioning and then draws updates
        onto the screen from this.'''
        quickSortPivot, quickSortLeft, quickSortRight = self.quickSortInstance.pivotIdx, self.quickSortInstance.leftIdx, self.quickSortInstance.rightIdx
        if quickSortPivot != self.pivotPointer:
            self.pivotPointer.MovePointer(quickSortPivot)
        if quickSortLeft != self.leftPointer:
            self.leftPointer.MovePointer(quickSortLeft)
        if quickSortRight != self.rightPointer:
            self.rightPointer.MovePointer(quickSortRight)
            
        self.pivotPointer.RefreshPointer()
        self.leftPointer.RefreshPointer()
        self.rightPointer.RefreshPointer()
        