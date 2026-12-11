


def search(arr, x):
    n = len(arr)
    
    # Iterate over the array in order to
    # find the key x
    for i in range(0, n):
        if (arr[i] == x):
            return i
    return -1

if __name__ == "__main__":
    arr = [2, 3, 4, 10, 40]
    x = 10

    result = search(arr, x)
    if(result == -1):
        print("Element is not present in array")
    else:
        print("Element is present at index", result)
        






def binary_search(arr, x):
    left = 0
    right = len(arr) - 1

    while left <= right:
        middle = (left + right) // 2

        if arr[middle] == x:
            return middle

        elif arr[middle] < x:
            left = middle + 1

        else:
            right = middle - 1

    return -1



arr = [2, 3, 4, 10, 40]
x = 10
result = binary_search(arr, x)

if result == -1:
    print("Element is not present in array")
else:
    print("Element is present at index", result)
    

    
    


def binary_search(arr, x):
    left = 0
    right = len(arr) - 1
    steps = 0

    while left <= right:
        steps += 1
        middle = (left + right) // 2

        if arr[middle] == x:
            return middle, steps

        elif arr[middle] < x:
            left = middle + 1

        else:
            right = middle - 1

    return -1, steps

arr = [2, 3, 4, 10, 40]
x = 10
result, steps = binary_search(arr, x)

print("Index:", result)
print("Binary Search Steps:", steps)







def binary_search(arr, x):
    left = 0
    right = len(arr) - 1
    steps = 0

    while left <= right:
        steps += 1
        middle = (left + right) // 2

        if arr[middle] == x:
            return middle, steps

        elif arr[middle] < x:
            left = middle + 1

        else:
            right = middle - 1

    return -1, steps

arr = list (range(1,101))
x = 99
result, steps = binary_search(arr, x)

print("Index:", result)
print("Binary Search Steps:", steps)







def linear_search(arr, x):
    steps = 0

    for i in range(len(arr)):
        steps += 1

        if arr[i] == x:
            return i, steps

    return -1, steps


arr = list(range(1, 101))
x = 99

result, steps = linear_search(arr, x)

print("Index:", result)
print("Linear Search Steps:", steps)







def nested_loop(n):
    steps = 0

    for i in range(n):
        for j in range(n):
            steps += 1

    return steps


n = 5

result = nested_loop(n)

print("n =", n)
print("Steps =", result)






def nested_loop(n):
    steps = 0

    for i in range(n):
        for j in range(n):
            steps += 1

    return steps


n = 10

result = nested_loop(n)

print("n =", n)
print("Steps =", result)






def nested_loop(n):
    steps = 0

    for i in range(n):
        for j in range(n):
            steps += 1

    return steps


n = 640

result = nested_loop(n)

print("n =", n)
print("Steps =", result)







def constant_time(arr):
    return arr[0]


arr = [10, 20, 30, 40, 50]

print(constant_time(arr))


def constant_time(arr):
    return arr[3]


arr = [10, 20, 30, 40, 50]

print(constant_time(arr))






def logarithmic(n):
    steps = 0

    while n > 1:
        n = n // 2
        steps += 1

    return steps


print(logarithmic(100))







def constant_time(arr):
    return arr[0]


def logarithmic_time(n):
    steps = 0

    while n > 1:
        n = n // 2
        steps += 1

    return steps


def linear_time(arr):
    steps = 0

    for item in arr:
        steps += 1

    return steps


def quadratic_time(n):
    steps = 0

    for i in range(n):
        for j in range(n):
            steps += 1

    return steps


arr = list(range(1, 101))
n = 100


print("O(1) result:", constant_time(arr))

print("O(log n) steps:", logarithmic_time(n))

print("O(n) steps:", linear_time(arr))

print("O(n^2) steps:", quadratic_time(n))




for i in range(n):
    print(i)
    

for i in range(n):
    for j in range(n):
        print(i, j)
        
        
print("hello")
print("python")
print(5 + 3)


while n > 1:
    n = n // 2