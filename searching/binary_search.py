def search(arr,goal):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (high + low) //2
        guess = arr[mid]
        if guess == goal:
            return mid
        elif guess > goal:
            high = arr[mid]-1
        else:
            low = arr[mid]
    return None

my_list = [1,3,5,7,9]

print(search(my_list,3))
print(search(my_list,-1))
            