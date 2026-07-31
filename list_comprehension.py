#here we will learn how list comprehension makes the code more efficient

# for multiplying all the elements in list by 2 
# ******Normal Code*******
li = []
for i in range(1,11):
    li.append(i*2)
    
print(li)
    
# ******List Comprehension*******
li = [n*2 for n in range(1,11)]
print(li)

