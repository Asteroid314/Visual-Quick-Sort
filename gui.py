from quicksort import *
import tkinter
from errors import *
from typing import Callable
from enum import Enum, auto

class TutorialState(Enum):
    IDLE = auto()
    PARTITION_RUNNING = auto()
    QUICK_SORT_RUNNING = auto()

class Pointer:
    def __init__(self, colour : str, idx : int, array : list, latches : bool):
        self.colour = colour
        self.idx = idx
        self.defaultIdx = self.idx
        self.array : list[tkinter.Label] = array
        self.defaultColour = "White" #colour of default elements in the array
        self.latches = latches
        if self.latches:
            self.latchChar = self.array[self.idx].cget("text")
        
    def InitialisePointer(self) -> None:
        if self.idx >= len(self.array):
            raise IndexError("The index set for this pointer is greater than the length of the array")
        else:
            self.array[self.idx].config(bg = self.colour)
            
    def RefreshPointerAndArray(self, newArray : list) -> None:
        '''Refreshes the pointer to make sure overlaps do not cause it to disappear. Also if the pointer is latched to a character makes sure it follows
        it at all times.'''
        #refresh array
        self.array = newArray
        #refresh pointer
        if self.latches:
            self.array[self.idx].config(bg = self.defaultColour)
            for index, element in enumerate(self.array):
                if element.cget("text") == self.latchChar:
                    self.idx = index
                    break
                
        self.array[self.idx].config(bg = self.colour)
    
    def MovePointer(self, newIdx : int) -> None:
        '''Function to move the pointer to another character. Will not work for pointers that are latched to a character since they cannot be moved to another character.'''
        if not self.latches:
            if type(newIdx) != int:
                raise TypeError("newIdx must be of type integer")
            elif newIdx >= len(self.array):
                raise IndexError(f"Trying to move the pointer to an index that does not exist in the array: {newIdx}")
            else:
                if self.idx == newIdx: return
                else:
                    self.array[self.idx].config(bg = self.defaultColour)
                    self.idx = newIdx
                    self.array[self.idx].config(bg = self.colour)
            return
    
    def HidePointer(self):
        '''Function to stop the pointer displaying temporarily'''
        self.array[self.idx].config(bg = self.defaultColour)
        
    def ShowPointer(self):
        '''Function to show the pointer again.'''
        self.array[self.idx].config(bg = self.colour)
    
    def ResetPointer(self):
        self.MovePointer(self.defaultIdx)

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
        self.quickSortInstance = QuickSortClass(0, 1, len(self.array))
        self.partitionInstructions, self.quickSortInstructions = None, None
        self.pivotPointer, self.leftPointer, self.rightPointer = None, None, None
        self.tutorialState = TutorialState.IDLE
        

    def RunTkinter(self) -> None:
        '''Initialises the geometry of tkinter screen and runs it'''
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.title("QUICK SORT DEMONSTRATION")
        self.root.mainloop()

    def DrawArrayOnScreen(self, firstTime : bool) -> None:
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

    def DrawTextLabel(self, firstTime : bool, newText: str | None = None) -> None:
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
                self.textBox.config(text=newText)
            else:
                raise UndefinedError("Trying to write no text to text box.")

    def DrawButton(self, txt : str, functionToCall: Callable[[], None]) -> None:
        '''The routine used to draw the buttons which run them through quicksort tutorial and partitioning tutorial. It is only meant for these use cases.'''
        self.buttonsArray.append(tkinter.Button(
            self.root,
            text = txt,
            font = "Arial",
            bg = "White", 
            command = functionToCall
            ).pack(pady = 10))

    def InitialisePointers(self, pivotColour : str, leftColour : str, rightColour : str) -> None:
        '''A function to create pivot pointer, left pointer and right pointer. The pivot pointer is always the first element'''
        self.pivotPointer = Pointer(pivotColour, 0, self.labels, True)
        self.leftPointer = Pointer(leftColour, 1, self.labels, False)
        self.rightPointer = Pointer(rightColour, len(self.array) - 1, self.labels, False)
        
        self.pivotPointer.InitialisePointer()
        self.leftPointer.InitialisePointer()
        self.rightPointer.InitialisePointer()
        
    def RefreshPointers(self):
        '''Just refreshes the three pointers'''
        self.pivotPointer.RefreshPointerAndArray(self.labels)
        self.leftPointer.RefreshPointerAndArray(self.labels)
        self.rightPointer.RefreshPointerAndArray(self.labels)
        
    def ResetPointers(self):
        '''Just resets the three pointers'''
        self.pivotPointer.ResetPointer()
        self.leftPointer.ResetPointer()
        self.rightPointer.ResetPointer()
        

    def PerformPartitionTutorial(self) -> None:
        '''Called when partition tutorial pressed. Undergoes the tutorial for how partitioning from the pivot works.'''
        if self.tutorialState == TutorialState.QUICK_SORT_RUNNING:
            self.DrawTextLabel(False, "Please do not run two tutorials consecutively.")
            return
        self.tutorialState = TutorialState.PARTITION_RUNNING
        if self.partitionInstructions is None:
            self.partitionInstructions = self.quickSortInstance.Partition(self.array, True) #we do want steps for this as it is part of the tutorial
        try:
            nextYield = next(self.partitionInstructions)
            self.DrawTextLabel(False, nextYield[0])
            self.array = nextYield[2]
            self.DrawArrayOnScreen(False)
            self.ReceiveQuickSortData(nextYield[1])
        except StopIteration:
            self.tutorialState = TutorialState.IDLE
            self.DrawTextLabel(False, "Partitioning tutorial complete!")
            self.ResetPointers()
            self.RefreshPointers()
        
    def PerformQuickSortTutorial(self) -> None:
        '''Called when self.nextButton is pressed. Undergoes the tutorial for how quickSort works 
        without manually performing the partitioning tutorial repeatedly'''
        if self.tutorialState == TutorialState.PARTITION_RUNNING:
            self.DrawTextLabel(False, "Please do not run two tutorials consecutively.")
            return
        self.tutorialState = TutorialState.QUICK_SORT_RUNNING
        if self.quickSortInstructions is None:
            self.quickSortInstructions = self.quickSortInstance.QuickSort(self.array, True)
        try:
            nextYield = next(self.quickSortInstructions)
            self.DrawTextLabel(False, nextYield[0])
            self.array = nextYield[2]
            self.DrawArrayOnScreen(False)
            self.ReceiveQuickSortData(nextYield[1])
            self.leftPointer.HidePointer()
            self.rightPointer.HidePointer()
        except StopIteration:
            self.tutorialState = TutorialState.IDLE
            self.DrawTextLabel(False, "Quick Sort tutorial complete!")
            self.ResetPointers()
            self.RefreshPointers()
            
    def ResetTutorial(self) -> None:
        '''Resets everything. Means that the same gui instance can be used for several tutorials'''
        pass
        
        
    def ReceiveQuickSortData(self, switch : bool) -> None:
        '''Two modes: do nothing or update pointers'''
        quickSortPivotIdx, quickSortLeftIdx, quickSortRightIdx = self.quickSortInstance.pivotIdx, self.quickSortInstance.leftIdx, self.quickSortInstance.rightIdx
        if switch:
            if quickSortPivotIdx != self.pivotPointer.idx:
                self.pivotPointer.MovePointer(quickSortPivotIdx)
            if quickSortLeftIdx != self.leftPointer.idx:
                self.leftPointer.MovePointer(quickSortLeftIdx)
            if quickSortRightIdx != self.rightPointer.idx:
                self.rightPointer.MovePointer(quickSortRightIdx)        
        self.RefreshPointers()