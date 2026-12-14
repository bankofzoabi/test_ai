# selection sort

list = [29, 10, 14, 37, 13, 5, 21]

def selection_sort(list): 
     n = len(list)
     for i in range (n -1) : 
         minimum = i 
         for j in range (i + 1, n) : 
             if list[j] < list [minimum] :
                 minimum = j 
                 
         if minimum != i : 
            # swap 
            list [minimum] , list [i] = list [i] , list [minimum]
            
     return list 
 
print (selection_sort(list))

