def bubble_sort(arr):
    n = len(arr)

    # iterate through the list with i pointer
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        
        if not swapped:
            break


# Testing of the bubble sort
my_list = [7, 4, 2 , 66 , 22, 55, 57, 99]

# invoking bubble sort function
bubble_sort(my_list)

# print the sorted array

print("Sorted Array : ", my_list)