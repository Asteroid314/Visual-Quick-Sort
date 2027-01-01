from misc import *
from typing import Iterator
from errors import *
from gui import ArrayElement

class QuickSortClass:
    def __init__(self, pivotPointer: Pointer, leftPointer: Pointer, rightPointer: Pointer):
        self.pivotPointer = pivotPointer
        self.leftPointer = leftPointer
        self.rightPointer = rightPointer
        
    def DebugPointers(self, arr):
        if self.pivotPointer.idx >= len(arr) or self.pivotPointer.idx < 0 \
        or self.leftPointer.idx >= len(arr) or self.leftPointer.idx < 0 \
        or self.rightPointer.idx >= len(arr) or self.rightPointer.idx < 0:
            raise ValueError("Pointers must point to an element inside the array")
        
    def _Partition(self, arr : list[ArrayElement]) -> Iterator:
        '''This picks the first element of arr as the pivot, 
        and forces elements smaller than the pivot to the left and elements larger than it to the right. Wants steps stops
        the generation of steps which are used in the tutorial example'''
        self.DebugPointers(arr)
        if len(arr) == 1:
            return 0
        elif len(arr) == 2:
            if arr[1].value > arr[0].value: return 0
            else:
                tmp = arr[1]
                arr[1] = arr[0]
                arr[0] = tmp
                return 1
        else:
            yield (f"Pointer set to first element in \n arr: {arr[self.pivotPointer.idx].value}", False, arr)
            yield (f"Left and right set to the second \n and last element in \n arr: {arr[self.leftPointer.idx].value}, {arr[self.rightPointer.idx].value}", False, arr)
            while self.leftPointer.idx < self.rightPointer.idx:
                while arr[self.leftPointer.idx].value <= arr[self.pivotPointer.idx].value and self.leftPointer.idx < len(arr)-1:
                    self.leftPointer.MovePointer(self.leftPointer.idx + 1)
                    yield (f"Left incremented \n as {arr[self.leftPointer.idx - 1].value} <= {arr[self.pivotPointer.idx].value}", True, arr)
                    
                while arr[self.rightPointer.idx].value >= arr[self.pivotPointer.idx].value and self.rightPointer.idx >= 1:
                    self.rightPointer.MovePointer(self.rightPointer.idx - 1)
                    yield (f"Right decremented \n as {arr[self.rightPointer.idx + 1].value} >= {arr[self.pivotPointer.idx].value}", True, arr)

                if self.leftPointer.idx < self.rightPointer.idx: #default case
                    tmp = arr[self.leftPointer.idx]
                    arr[self.leftPointer.idx] = arr[self.rightPointer.idx]
                    arr[self.rightPointer.idx] = tmp
                    yield ("Left was not larger than right, so \n we swap the values of left and right \n (NOT THE POINTERS) and continue.", False, arr)

            if self.leftPointer.idx >= self.rightPointer.idx:
                self.leftPointer.HidePointer()
                tmp = arr[self.pivotPointer.idx]
                arr[self.pivotPointer.idx] = arr[self.rightPointer.idx]
                arr[self.rightPointer.idx] = tmp
                yield ("Left and right have crossed, \n so we swap pivot and right value \n and partition was successful. \n Everything before the shown pointer \n is smaller than it and everything \n after is greater.", True, arr)
                return self.rightPointer.idx

    def Partition(self, arr : list[ArrayElement], wantsSteps : bool) -> int | Iterator:
        '''A function that can choose whether to run the partition in normal mode or in stepping mode'''
        generator = self._Partition(arr)
        if not wantsSteps:
            while True:
                try:
                    next(generator)
                except StopIteration as e:
                    return e.value
        else:
            return generator

    def _QuickSort(self, arr : list[ArrayElement]) -> Iterator:
        if len(arr) <= 1:
            return arr
        else:
            firstPartition = self.Partition(arr, False)
            lhs = arr[:firstPartition]
            yield (f"Take the left hand side up to \n and not including the partition itself: {[v.value for v in lhs]}", False, arr)
            rhs = arr[firstPartition + 1:]
            yield (f"Take the right hand side \n from and not including the partition itself \n to the end of the arr: {[v.value for v in rhs]}", False, arr)
            sortedLhs = self.QuickSort(lhs, True)
            sortedRhs = self.QuickSort(rhs, True)
            yield from sortedLhs
            yield from sortedRhs
            
            return self.QuickSort(lhs, False) + [arr[firstPartition]] + self.QuickSort(rhs, False)

    def QuickSort(self, arr : list[ArrayElement], wantsSteps : bool) -> list[ArrayElement] | Iterator:
        quickSortGenerator = self._QuickSort(arr)
        if not wantsSteps:
            while True:
                try:
                    next(quickSortGenerator)
                except StopIteration as e:
                    return e.value
        else:
            return quickSortGenerator