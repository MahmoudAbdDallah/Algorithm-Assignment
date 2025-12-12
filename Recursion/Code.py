def is_sorted(arr, index=0):
    
    if index == len(arr) - 1:
        return True

    
    if arr[index] > arr[index + 1]:
        return False

    
    return is_sorted(arr, index + 1)



array1 = [1, 2, 3, 4, 5]
array2 = [1, 3, 2, 4]

print(is_sorted(array1))   
print(is_sorted(array2))   
