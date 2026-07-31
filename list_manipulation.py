#list manipulation : add and remove items

fruits = ["apple","banana","strawberry","Litchi","pineapple"]

for fruit in fruits:# printing the elements of list 
    print(fruit, end=" ")
print("")
    
fruits.append("Avocado")

for fruit in fruits:# prinnting the elements of list after appending
    print(fruit, end=" ")
print("")

fruits.pop(1)


for fruit in fruits:
    print(fruit, end=" ")#printing the list of elements after poping an element
print("")
