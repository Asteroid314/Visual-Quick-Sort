from misc import *
from quicksort import *
import tkinter
from errors import *
from typing import Callable
from copy import deepcopy

class Gui:
    def __init__(self, array : list, width : str = '750', height : str = '750'):
        #Array
        self.array = [ArrayElement(idx, val) for idx, val in enumerate(array)]
        self.arrayReplica = deepcopy(self.array)
        
        #Screen geometry variables
        self.width = width
        self.height = height
        
        #Tkinter based GUI variables
        self.root = tkinter.Tk()
        self.textBox = None #this is needed so that you can write each instruction to the text box
        self.labels : list[tkinter.Label] = []
        self.buttonsArray = []
        
        #Quick Sort variables
        self.quickSortInstance = None
        self.partitionInstructions, self.quickSortInstructions = None, None
        self.pivotPointer, self.leftPointer, self.rightPointer = None, None, None
        self.tutorialState = TutorialState.IDLE
        
    def RunTkinter(self) -> None:
        '''Initialises the geometry of tkinter screen and runs it'''
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.title("QUICK SORT DEMONSTRATION")
        self.root.mainloop()

    def DrawArrayOnScreen(self, firstTime : bool) -> None:
        '''Draws the initial array on screen. Has options to either redraw or initially draw depending on whether it is the first time or not.'''
        if firstTime:
            self.frame = tkinter.Frame(self.root)
            self.frame.pack(expand=True)

            for idx, val in enumerate(self.array):
                label = tkinter.Label(
                    self.frame,
                    text=str(val.value),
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
                self.labels[idx].config(text=str(val.value))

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
                height = 10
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
        '''A function to create pivot pointer, left pointer and right pointer. This also initialises the instance of quick sort.'''
        self.pivotPointer = Pointer(pivotColour, 0, self.labels, self.array, True)
        self.leftPointer = Pointer(leftColour, 1, self.labels, self.array, False)
        self.rightPointer = Pointer(rightColour, len(self.array) - 1, self.labels, self.array, False)
        
        self.pivotPointer.InitialisePointer()
        self.leftPointer.InitialisePointer()
        self.rightPointer.InitialisePointer()
        
        self.quickSortInstance = QuickSortClass(self.pivotPointer, self.leftPointer, self.rightPointer)
        
    def RefreshPointers(self):
        '''Just refreshes the three pointers'''
        self.leftPointer.RefreshPointerAndArrays(self.labels, self.array)
        self.rightPointer.RefreshPointerAndArrays(self.labels, self.array)
        self.pivotPointer.RefreshPointerAndArrays(self.labels, self.array)
        
    def ResetPointers(self):
        '''Just resets the three pointers'''
        self.leftPointer.ResetPointer()
        self.rightPointer.ResetPointer()
        self.pivotPointer.ResetPointer()
        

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
            self.array = self.arrayReplica
            self.DrawArrayOnScreen(False)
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
            self.array = self.arrayReplica
            self.DrawArrayOnScreen(False)
            self.ResetPointers()
            self.RefreshPointers()
            
    def ResetTutorial(self) -> None:
        '''Resets everything. Means that the same gui instance can be used for several tutorials'''
        pass
 
    def ReceiveQuickSortData(self, switch : bool) -> None:
        '''Two modes: do nothing or update non-latched pointers (a.k.a left and right) so that they move to their new positions.'''
        quickSortLeftIdx, quickSortRightIdx = self.quickSortInstance.leftPointer.idx, self.quickSortInstance.rightPointer.idx
        if switch:
            if quickSortLeftIdx != self.leftPointer.idx:
                self.leftPointer.MovePointer(quickSortLeftIdx)
            if quickSortRightIdx != self.rightPointer.idx:
                self.rightPointer.MovePointer(quickSortRightIdx)        
        self.RefreshPointers()