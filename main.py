from gui import Gui

def RunMain():
    myGui = Gui([3,7,4,6])
    myGui.DrawArrayOnScreen()
    myGui.RunTkinter()
    myGui.InitialiseTextLabel()

RunMain()