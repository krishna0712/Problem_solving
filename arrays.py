# In python, we use lists which in some other languages is also called arrays

# Operations ins lists are :

# insertions
fruits = ["apple",'banana',"papaya","strawberry","pineapple"]
# fruits.insert(3,"avocado")
# print(fruits)

# append : it inserts the value at the end of the list

fruits.append("craneberry")
print(fruits)

# pop: deletes the last item if not specified

fruits.pop()
print(fruits)

# traverse: travelling through the list

for fruit in fruits:
    print(f"I like {fruit}")