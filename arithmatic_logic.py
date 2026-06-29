# 1. arithmatic and conditional logic
def calculate(a,b):
    if a*b <= 1000:
        return a*b
    else:
        return a+b


first = calculate(200,100)

print("the result is ", first)

second = calculate(2,100)
print("the result is ",second)
