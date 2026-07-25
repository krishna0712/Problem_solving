#string indexing and even slicing..............
# here we will display only those character stored dinn the even index


string = "b"

# Hey How are you guys doinng today ?"
for st in string:
    if string.index(st) % 2 == 0:
        print(st)
    else:
        pass