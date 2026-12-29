from typing import Iterator

class QuickSort:
    def __init__(self, array, pivotIdx, leftIdx, rightIdx):
        self.array = array
        self.pivotIdx = pivotIdx
        self.leftIdx = leftIdx
        self.rightIdx = rightIdx
        
    def _Partition(self) -> Iterator:
        '''This picks the first element of self.array as the pivot, 
        and forces elements smaller than the pivot to the left and elements larger than it to the right. Wants steps stops
        the generation of steps which are used in the tutorial example'''

        if len(self.array) == 1:
            return 0
        elif len(self.array) == 2:
            if self.array[1] > self.array[0]: return 0
            else:
                tmp = self.array[1]
                self.array[1] = self.array[0]
                self.array[0] = tmp
                return 1
        else:
            yield f"Pointer set to first element in \n self.array: {self.array[self.pivotIdx]}"
            yield f"Left and right set to the second \n and last element in \n self.array: {self.array[self.leftIdx]}, {self.array[self.rightIdx]}"
            while self.leftIdx < self.rightIdx:
                while self.array[self.leftIdx] <= self.array[self.pivotIdx] and self.leftIdx < len(self.array)-1:
                    self.leftIdx += 1
                    yield f"Left incremented as {self.array[self.leftIdx - 1]} <= {self.array[self.pivotIdx]}"
                    
                while self.array[self.rightIdx] >= self.array[self.pivotIdx] and self.rightIdx >= 1:
                    self.rightIdx -= 1
                    yield f"Right decremented as {self.array[self.rightIdx + 1]} >= {self.array[self.pivotIdx]}"

                if self.leftIdx < self.rightIdx: #default case
                    yield "Left was not larger than right, so we swap left and right and continue"
                    tmp = self.array[self.rightIdx]
                    self.array[self.rightIdx] = self.array[self.leftIdx]
                    self.array[self.leftIdx] = tmp

                elif self.leftIdx >= self.rightIdx:
                    yield "Left and right have crossed, \n so we swap pointer and right \n and partition was successful"
                    tmp = self.array[self.rightIdx]
                    self.array[self.rightIdx] = self.array[self.pivotIdx]
                    self.array[self.pivotIdx] = tmp
                    return self.rightIdx

    def Partition(self, wantsSteps):
        '''A function that can choose whether to run the partition in normal mode or in stepping mode'''
        generator = self._Partition()

        if not wantsSteps:
            while True:
                try:
                    next(generator)
                except StopIteration as e:
                    return e.value
        else:
            return generator

    def _QuickSort(self) -> Iterator:
        if len(self.array) <= 1:
            return self.array
        else:
            firstPartition = self.Partition(self.array, False)
            lhs = self.array[:firstPartition]
            yield f"Take the left hand side up to \n and not including the partition itself: {lhs}"
            rhs = self.array[firstPartition + 1:]
            yield f"Take the right hand side \n from and not including the partition itself \n to the end of the self.array: {rhs}"
            return QuickSort(lhs, False) + [self.array[firstPartition]] + QuickSort(rhs, False)

    def QuickSort(self, wantsSteps):
        quickSortGenerator = self._QuickSort(self.array)

        if not wantsSteps:
            while True:
                try:
                    next(quickSortGenerator)
                except StopIteration as e:
                    return e.value
        else:
            return quickSortGenerator