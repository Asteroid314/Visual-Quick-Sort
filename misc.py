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
        self.visible = True
        if self.latches:
            self.latchIdx = self.array[self.idx].id
        
    def InitialisePointer(self) -> None:
        if self.idx < 0 or self.idx >= len(self.labels):
            raise IndexError(f"The pointer with index {self.idx} does not point inside the array")
        else:
            self.labels[self.idx].config(bg = self.colour)
        
        if self.latches:
            self.latchIdx = self.array[self.idx].id
            print(self.latchIdx)
        
    def LatchToCurrent(self) -> None:
        '''A function to latch the value of the pointer to an element, allowing pointers to be latched during runtime'''
        if not self.latches: self.latches = True
        self.latchIdx = self.array[self.idx].id
            
    def RefreshPointerAndArrays(self, newLabels : list | None = None, newArray : list | None = None) -> None:
        '''Refreshes the pointer to make sure overlaps do not cause it to disappear. Also if the pointer is latched to a character makes sure it follows
        it at all times.'''
        #refresh labels
        if newLabels is not None:
            self.labels = newLabels
        if newArray is not None:
            self.array = newArray
        #refresh pointer
        if self.latches:
            if self.visible:
                self.labels[self.idx].config(bg = self.defaultColour)
            for index, element in enumerate(self.array):
                if element.id == self.latchIdx:
                    self.idx = index
                    break
                elif index == len(self.array) - 1:
                    raise ValueError(f"Latched value has been removed from the array")
        if self.visible:
            self.labels[self.idx].config(bg = self.colour)
    
    def MovePointer(self, newIdx : int) -> None:
        '''Function to move the pointer to another character. Will not work for pointers that are latched to a character since they cannot be moved to another character.'''
        if not self.latches:
            if type(newIdx) != int:
                raise TypeError("newIdx must be of type integer")
            elif newIdx >= len(self.labels) or newIdx < 0:
                raise IndexError(f"newIdx out of range: {newIdx}")
            else:
                if self.idx == newIdx: return
                else:
                    if self.visible:
                        self.labels[self.idx].config(bg = self.defaultColour)
                    self.idx = newIdx
                    if self.visible:
                        self.labels[self.idx].config(bg = self.colour)
            return
    
    def HidePointer(self) -> None:
        '''Function to stop the pointer displaying temporarily'''
        if self.visible:
            self.labels[self.idx].config(bg = self.defaultColour)
            self.visible = False
        
    def ShowPointer(self) -> None:
        '''Function to show the pointer again.'''
        if not self.visible:
            self.labels[self.idx].config(bg = self.colour)
            self.visible = True
    
    def ResetPointer(self, newIdx : None | int = None) -> None:
        '''Resets the pointer back to its default index or a new one if chosen. This overrides latched pointers as well'''
        if newIdx is None:
            if not self.visible:
                self.ShowPointer()
            self.MovePointer(self.defaultIdx)
            self.idx = self.defaultIdx
        else:
            if type(newIdx) != int:
                raise Exception("New index must be an integer")
            if not 0 <= newIdx < len(self.array):
                raise Exception("New index must be pointing to an element inside the array")
            if self.latches:
                self.latchIdx = self.array[newIdx].id
            self.idx = self.defaultIdx = newIdx