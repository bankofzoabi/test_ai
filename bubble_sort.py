# bubble sort 

list = [5, 1, 4, 2, 8, 3, 6]

def bubble_sort(list) : 
    n = len(list)
    for i in range (n -1) : 
        swapped = False
        for j in range (n - 1 - i ) : 
            if list [j+1] < list[j] : 
                # swap 
                list [j+1] , list[j] = list [j] , list [j+1]
                swapped = True 
                
        if not swapped : 
            break 
        
    return list 

# time complexity (O n 2)
# mem complexity O(1)

print(bubble_sort(list))
