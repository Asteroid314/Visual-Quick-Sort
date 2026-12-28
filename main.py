from gui import Gui
from quicksort import *

def RunMain():
    myGui = Gui([3,7,4,6])
    myGui.DrawArrayOnScreen(True)
    myGui.DrawTextLabel(True)
    myGui.AssignAndDrawPointers()
    myGui.DrawTextLabel(False, "Welcome to QuickSort!")
    myGui.DrawNextButton()
    myGui.RunTkinter()

RunMain()