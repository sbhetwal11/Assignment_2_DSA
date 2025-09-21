# Merge Sort Implementation
# Split list into two halves, sort each, then merge them back

def merge_sort(arr):
    # base case: 0 or 1 item = already sorted
    n = len(arr)
    if n <= 1:
        return arr[:]  # copy to avoid changing original
    
    # split the list
    mid = n // 2
    left = merge_sort(arr[:mid])   # sort first half
    right = merge_sort(arr[mid:])  # sort second half
    
    # merge both halves
    i = j = 0
    out = []
    
    # pick smallest from each half until one runs out
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    
    # add leftover items
    out.extend(left[i:])
    out.extend(right[j:])
    
    # return final sorted list
    return out


