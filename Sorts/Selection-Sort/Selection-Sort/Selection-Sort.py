#SELECTION SORT

arr = [64,25,12,22,11]
print(arr,len(arr))

for i in range(0,len(arr)):
    min_val = arr[i]
    min_index = i
    for j in range(i+1,len(arr)):
        print(arr[j],min_val)

        if arr[j] < min_val:
            min_val = arr[j]
            min_index = j

    
    if min_index != i:
        print("swap",arr[i],min_val)
        arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted Array: ",arr)