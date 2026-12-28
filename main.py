def partition(array):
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
        left = 1
        right = len(array) - 1
        while left < right:
            while array[left] <= array[pointer] and left < len(array)-1:
                left += 1
            while array[right] >= array[pointer] and right >= 1:
                right -= 1

            if left < right: #default case
                tmp = array[right]
                array[right] = array[left]
                array[left] = tmp

            elif left >= right:
                tmp = array[right]
                array[right] = array[pointer]
                array[pointer] = tmp
                return right #need the idx for the rest of quicksort

def quickSort(array):
    if len(array) <= 1:
        return array
    else:
        firstPartition = partition(array)
        lhs = array[:firstPartition]
        rhs = array[firstPartition + 1:]
        return quickSort(lhs) + [array[firstPartition]] + quickSort(rhs)