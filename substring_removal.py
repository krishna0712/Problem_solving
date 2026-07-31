# write a function tto remove characgtoer from a string starting from index 0 to n and return a new strinng 

def remove_char():
    
    word = input("Enter the complete word: ")
    index = int(input("Enter the n (0-n) range: "))
    result = word[index:]
    print("Result: ",result)
            
        
        
print("Removing character from a string : ")
remove_char()

# lesson Learnt: dont try to remove letters instead store the result from n in a new 

