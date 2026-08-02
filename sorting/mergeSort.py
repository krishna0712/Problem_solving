# merge sort - Divide and conquor technique 
#divide the array from its mid element till only 1 element is remaining
# then comapre the elements and
# merge them 

print("Merge Sort")


li = input("Enter the elements using space in between")
newli = list(map(int,li.split()))


def mergeSort(arr):
    if len(arr) <=1 : 
        return arr
    
    mid = len(arr)//2

    left = arr[:mid]
    right = arr[mid:]

    left_sorted = mergeSort(left)
    right_sorted = mergeSort(right)

    return merge(left_sorted,right_sorted)
    


def merge(left,right):
    merged= []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i]<right[j]:
            merged.append(left[i])
            i+=1
        else:
            merged.append(right[j])
            j+=1
    while i < len(left):
        merged.append(left[i])
        i+=1
    while j < len(right):
        merged.append(right[j])
        j+=1
    return merged
        
result = mergeSort(newli)

print(result)

# result = mergeSort(newli)
# print(result)


