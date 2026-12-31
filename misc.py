import tkinter
from dataclasses import dataclass
from enum import Enum, auto

class TutorialState(Enum):
    '''Class used to show the state of a tutorial. This is done to stop people from breaking the program 
    by running several tutorials consecutively.'''
    IDLE = auto()
    PARTITION_RUNNING = auto()
    QUICK_SORT_RUNNING = auto()

@dataclass
class ArrayElement:
    '''id: a unique id that each character in an array has so that pointers can trace to it.
       value: the value of the element in the array'''
    id : int
    value : int

class Pointer:
    def __init__(self, colour : str, idx : int, labels : list[tkinter.Label], array: list[ArrayElement], latches : bool):
        self.colour = colour
        self.idx = idx
        self.defaultIdx = self.idx
        self.labels : list[tkinter.Label] = labels
        self.defaultColour = "White" #colour of default elements in the array
        self.latches = latches
        self.array = array
        if self.latches:
            self.latchIdx = self.array[self.idx].id
        
    def InitialisePointer(self) -> None:
        if self.idx >= len(self.labels):
            raise IndexError("The index set for this pointer is greater than the length of the array")
        else:
            self.labels[self.idx].config(bg = self.colour)
            
    def RefreshPointerAndArrays(self, newLabels : list, newArray : list) -> None:
        '''Refreshes the pointer to make sure overlaps do not cause it to disappear. Also if the pointer is latched to a character makes sure it follows
        it at all times.'''
        #refresh labels
        self.labels = newLabels
        self.array = newArray
        #refresh pointer
        if self.latches:
            self.labels[self.idx].config(bg = self.defaultColour)
            for index, element in enumerate(self.array):
                if element.id == self.latchIdx:
                    self.idx = index
                
        self.labels[self.idx].config(bg = self.colour)
    
    def MovePointer(self, newIdx : int) -> None:
        '''Function to move the pointer to another character. Will not work for pointers that are latched to a character since they cannot be moved to another character.'''
        if not self.latches:
            if type(newIdx) != int:
                raise TypeError("newIdx must be of type integer")
            elif newIdx >= len(self.labels):
                raise IndexError(f"Trying to move the pointer to an index that does not exist in the array: {newIdx}")
            else:
                if self.idx == newIdx: return
                else:
                    self.labels[self.idx].config(bg = self.defaultColour)
                    self.idx = newIdx
                    self.labels[self.idx].config(bg = self.colour)
            return
    
    def HidePointer(self):
        '''Function to stop the pointer displaying temporarily'''
        self.labels[self.idx].config(bg = self.defaultColour)
        
    def ShowPointer(self):
        '''Function to show the pointer again.'''
        self.labels[self.idx].config(bg = self.colour)
    
    def ResetPointer(self):
        self.MovePointer(self.defaultIdx)