

# linear search (brute force)

list = [3, 8, 11, 14, 18, 22, 27, 35] 

def linear_search(list,item) : 
    for i in range (len(list)) : 
        if list[i] == item : 
            return i 
        
    return None 

# time complexitty O(n)
# mem complexity O(1)

"""

print (linear_search(list , 3))
print (linear_search(list , 8))
print (linear_search(list , 11))
print (linear_search(list , 14))
print (linear_search(list , 18)) 
print (linear_search(list , 22))
print (linear_search(list , 27))
print (linear_search(list , 35))

"""




def binary_search(list,item) : 
    low = 0 
    high = len(list) -1 
    while low <= high :
        mid = (high - low) //2 + low 
        
        if item == list[mid] : 
            return mid
        
        elif item > list [mid] : 
            low = mid +1 
        
        else : 
            high = mid -1 
            
    return None 

# time complexity (log n)
# mem omplexity O(1) 

list = [3, 8, 11, 14, 18, 22, 27, 35] 

print (binary_search(list , 3))
print (binary_search(list , 8))
print (binary_search(list , 11))
print (binary_search(list , 14))
print (binary_search(list , 18))
print (binary_search(list , 22))
print (binary_search(list , 27))
print (binary_search(list , 35))







