def choose_sort(arr):
    for i in range(len(arr)- 1):
        for j in range(i+1, len(arr)):
            if(arr[i] > arr[j]):
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
    return arr

arr = [64, 34, 25, 12, 22, 11, 90]
print("排序前：", arr)
choose_sort(arr)
print("排序后：", arr)