def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1        
        else:
            high = mid - 1       
    return -1

print(binary_search([3, 8, 12, 20, 31], 20))            
