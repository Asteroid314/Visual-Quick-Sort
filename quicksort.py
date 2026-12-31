from misc import *
from typing import Iterator
from errors import *
from gui import ArrayElement

class QuickSortClass:
    def __init__(self, pivotIdx: int, leftIdx: int, arrayLength: int):
        self.pivotIdx = pivotIdx
        self.leftIdx = leftIdx
        self.arrayLength = arrayLength
        self.rightIdx = self.arrayLength - 1
        
    @property
    def arrayLength(self) -> int:
        return self._arrayLength
    
    @arrayLength.setter
    def arrayLength(self, value : int):
        if value <= 0:
            raise ValueError("Array length must be 1 or greater!")
        
        self._arrayLength = value
        
    def _Partition(self, arr : list[ArrayElement]) -> Iterator:
        '''This picks the first element of arr as the pivot, 
        and forces elements smaller than the pivot to the left and elements larger than it to the right. Wants steps stops
        the generation of steps which are used in the tutorial example'''
        self.pivotIdx, self.leftIdx, self.rightIdx = 0, 1, len(arr) - 1
        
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
            yield (f"Pointer set to first element in \n arr: {arr[self.pivotIdx].value}", False, arr)
            yield (f"Left and right set to the second \n and last element in \n arr: {arr[self.leftIdx].value}, {arr[self.rightIdx].value}", False, arr)
            while self.leftIdx < self.rightIdx:
                while arr[self.leftIdx].value <= arr[self.pivotIdx].value and self.leftIdx < len(arr)-1:
                    self.leftIdx += 1
                    yield (f"Left incremented \n as {arr[self.leftIdx - 1].value} <= {arr[self.pivotIdx].value}", True, arr)
                    
                while arr[self.rightIdx].value >= arr[self.pivotIdx].value and self.rightIdx >= 1:
                    self.rightIdx -= 1
                    yield (f"Right decremented \n as {arr[self.rightIdx + 1].value} >= {arr[self.pivotIdx].value}", True, arr)

                if self.leftIdx < self.rightIdx: #default case
                    tmp = arr[self.leftIdx]
                    arr[self.leftIdx] = arr[self.rightIdx]
                    arr[self.rightIdx] = tmp
                    yield ("Left was not larger than right, so \n we swap the values of left and right \n (NOT THE POINTERS) and continue.", False, arr)

            if self.leftIdx >= self.rightIdx:
                tmp = arr[self.pivotIdx]
                arr[self.pivotIdx] = arr[self.rightIdx]
                arr[self.rightIdx] = tmp
                yield ("Left and right have crossed, \n so we swap pivot and right value \n and partition was successful", True, arr)
                return self.rightIdx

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
            print(firstPartition, 'first partition idx')
            lhs = arr[:firstPartition]
            yield (f"Take the left hand side up to \n and not including the partition itself: {lhs}", False, arr)
            rhs = arr[firstPartition + 1:]
            yield (f"Take the right hand side \n from and not including the partition itself \n to the end of the arr: {rhs}", False, arr)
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