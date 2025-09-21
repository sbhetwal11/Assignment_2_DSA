# Quick Sort Implementation
# Pick random pivot, split into three lists, sort recursively

import random

def quick_sort(arr):
    # base case: 0 or 1 item = already sorted
    n = len(arr)
    if n <= 1:
        return arr[:]
    
    # random pivot helps avoid bad splits
    pivot = arr[random.randrange(n)]
    
    # split into three parts
    less   = [x for x in arr if x < pivot]
    equal  = [x for x in arr if x == pivot]
    greater= [x for x in arr if x > pivot]
    
    # sort parts and combine
    return quick_sort(less) + equal + quick_sort(greater)