def binary_search(arr, i):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] > i:
            right = mid - 1
        elif arr[mid] < i:
            left = mid + 1
        else:
            return mid
    return -1


def binary_search_recursive(arr, i, left, right):
    left = 0
    right = len(arr) - 1
    mid = left + (right - left) // 2
    if arr[mid] == i:
        return mid
    elif arr[mid] < i:
        binary_search_recursive(arr, i, mid + 1, right )
    elif arr[mid] > i:
        binary_search_recursive(arr, i, left, mid - 1 )
    else:
        return -1

arr = [2, 3, 4, 10, 40, 50, 70, 80]
target = 10

# 迭代方法
# result = binary_search(arr, target)
result = binary_search_recursive(arr, target, 0, len(arr) - 1)
if result == -1:
    print(f"元素 {target} 不存在于数组中")
else:
    print(f"元素 {target} 在数组中的索引为 {result}")


