from typing import Iterator

def _Partition(array) -> Iterator:
    '''This picks the first element of an array as the pivot, 
    and forces elements smaller than the pivot to the left and elements larger than it to the right. Wants steps stops
    the generation of steps which are used in the tutorial example'''

    if len(array) == 1:
        return 0
    elif len(array) == 2:
        if array[1] > array[0]: return 0
        else:
            tmp = array[1]
            array[1] = array[0]
            array[0] = tmp
            return 1
    else:
        pointer = 0
        yield "Pointer set to first element in array"
        left = 1
        right = len(array) - 1
        yield "Left and right set to the second \n and last element in array"
        while left < right:
            while array[left] <= array[pointer] and left < len(array)-1:
                left += 1
                yield f"Left incremented as {array[left]} <= {array[pointer]}"
            while array[right] >= array[pointer] and right >= 1:
                right -= 1
                yield f"Right decremented as {array[right]} >= {array[pointer]}"

            if left < right: #default case
                yield "Left was not larger than right, so we swap left and right and continue"
                tmp = array[right]
                array[right] = array[left]
                array[left] = tmp

            elif left >= right:
                yield "Left and right have crossed, \n so we swap pointer and right \n and partition was successful"
                tmp = array[right]
                array[right] = array[pointer]
                array[pointer] = tmp
                return right

def Partition(array, wantsSteps):
    generator = _Partition(array)

    if not wantsSteps:
        while True:
            try:
                next(generator)
            except StopIteration as e:
                return e.value
    else:
        return generator

def _QuickSort(array) -> Iterator:
    if len(array) <= 1:
        return array
    else:
        firstPartition = Partition(array, False)
        lhs = array[:firstPartition]
        yield f"Take the left hand side up to and not including the partition itself: {lhs}"
        rhs = array[firstPartition + 1:]
        yield f"Take the right hand side from and not including the partition itself to the end of the array: {rhs}"
        return QuickSort(lhs, False) + [array[firstPartition]] + QuickSort(rhs, False)

def QuickSort(array, wantsSteps):
    quickSortGenerator = _QuickSort(array)

    if not wantsSteps:
        while True:
            try:
                next(quickSortGenerator)
            except StopIteration as e:
                return e.value
    else:
        return quickSortGenerator