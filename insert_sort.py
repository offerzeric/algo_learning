def insert_sort_recursive(arr, n):
    if n <= 1:
        return 
    insert_sort_recursive(arr, n - 1)
    i = n - 1
    key = arr[i]
    j = i - 1
    while arr[j] > key and j >= 0:
        arr[j + 1] = arr[j]
        j = j - 1
    arr[j + 1] = key
    

arr = [12, 11, 13, 5, 6]
print("排序前：", arr)
insert_sort_recursive(arr, len(arr))
print("排序后：", arr)