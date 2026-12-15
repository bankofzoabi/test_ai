# quick sort

def quick_sort(list, low = 0 , high = None) :
    if high is None :
        high = len (list) - 1 
        
    if low < high :
        # partitioning 
        p_index = partition (list, low, high)
        
        # recursion 
        quick_sort(list, low, p_index - 1) 
        quick_sort(list, p_index + 1, high) 
    
    return list 

def partition(list, low, high) : 
    pivot = list[high]
    i = low - 1 
    
    for j in range (low, high) : 
        if list [j] < pivot :
            i = i + 1 
            # swap j with i 
            list [j] , list [i] = list [i] , list [j] 
            
    # final swap 
    list [high], list [i+1] = list [i+1], list[high] 
    return i+1

list = [5, 2, 1, 1, 4]

print(quick_sort(list))