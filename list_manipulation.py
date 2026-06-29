#list manipulation : add and remove items

fruits = ["apple","banana","strawberry","Litchi","pineapple"]

for fruit in fruits:
    print(fruit, end=" ")
print("")
    
fruits.append("Avocado")

for fruit in fruits:
    print(fruit, end=" ")
print("")

fruits.pop(1)


for fruit in fruits:
    print(fruit, end=" ")
print("")
