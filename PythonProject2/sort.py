
#Bubble Sort
import time

start = time.time()

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

# #Insertion sort
# def insertion_sort(arr):
#     a = arr.copy()
#     for i in range(1, len(a)):
#         key = a[i]
#         j = i - 1
#         while j >= 0 and a[j] > key:
#             a[j + 1] = a[j]
#             j -= 1
#         a[j + 1] = key
#     return a
#
# #Selection sort
# def selection_sort(arr):
#     a = arr.copy()
#     for i in range(len(a)):
#         min_i = i
#         for j in range(i + 1, len(a)):
#             if a[j] < a[min_i]:
#                 min_i = j
#         a[i], a[min_i] = a[min_i], a[i]
#     return a
#
# # MArge sort
# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#
#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#
#     return merge(left, right)
#
#
# def merge(left, right):
#     result = []
#     i = j = 0
#
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1
#
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
end = time.time()

print(f"Ketgan vaqt: {end - start:.7f} sekund")

arr = [1, 7, 5, 9, 12, 4, 11]

print("Original:", arr)
print("Bubble Sort:", bubble_sort(arr))
