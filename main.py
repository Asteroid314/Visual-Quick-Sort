from gui import Gui
from quicksort import *

def RunMain():
    myGui = Gui([3, 7, 4, 6, 1, 7, 4])
    myGui.DrawArrayOnScreen(True)
    myGui.DrawTextLabel(True)
    myGui.InitialisePointers("Red", "Green", "Cyan")
    myGui.DrawTextLabel(False, "Welcome to QuickSort!")
    myGui.DrawButton("PARTITIONING TUTORIAL", myGui.PerformPartitionTutorial)
    myGui.DrawButton("QUICKSORT TUTORIAL", myGui.PerformQuickSortTutorial)
    myGui.DrawButton("FULL RESET", myGui.ResetTutorial)
    myGui.RunTkinter()

RunMain()