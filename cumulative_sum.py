#2. cumulative sum of a range of numbers............................................

n = int(input("Enter the range of number you want: "))
print(f"Printing the previous and current nmber in a range(0,{n})")
for i in range(0,n):
    if i == 0:
        print(f"current number {i} previous number {i}, sum : 0")
    else:
        print(f"current number {i} previous number {i-1}, sum : {i+i-1}")
        