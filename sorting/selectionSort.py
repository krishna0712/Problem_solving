# following is an example of selection sort

# take an array
def selection(arr: list):
    
    for i in range(len(arr)):
        mini = i
        for j in range(i+1,len(arr)):
            if arr[j]< arr[mini]:
                mini = j
        arr[i],arr[mini] = arr[mini],arr[i]
    return arr

sort = selection([4,10,2,5,3,7,2,4,1])
print(sort)