def Partition(array):
    '''This picks the first element of an array as the pivot, 
    and forces elements smaller than the pivot to the left and elements larger than it to the right.'''

    if len(array) == 1:
        return array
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
        yield "Left and right set to the second and last element in array"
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
                yield "Left and right have crossed, so we swap pointer and right and partition was successful"
                tmp = array[right]
                array[right] = array[pointer]
                array[pointer] = tmp
                return right

def QuickSort(array):
    if len(array) <= 1:
        return array
    else:
        firstPartition = Partition(array)
        lhs = array[:firstPartition]
        rhs = array[firstPartition + 1:]
        return QuickSort(lhs) + [array[firstPartition]] + QuickSort(rhs)