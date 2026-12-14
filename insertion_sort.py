# insertion sort

list = [12, 5, 8, 3, 15, 1]

def insertion_sort(list) : 
    for i in range (1, len(list)) :
        key = list [i] 
        j = i - 1
        
        while key < list[j] and j >= 0 :
            list [j+1] = list[j]
            j = j - 1 
            
        # insert
        
        list [j+1] = key 
        
    return list 

# time complexity O(n)2 

print(insertion_sort(list))
