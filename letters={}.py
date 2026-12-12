letters={}

sentence=str(input("Enter a sentence"))

for char in sentence:
    if char.isalpha():
        if char in letters:
            letters[char]=letters[char]+1
        else:
            letters[char]=1

p=False

if len(letters)==26:
    for values in letters.values():
        if values>0:
            p=True
        else:
            p=False 

if p==True:
    print("It is a panagram")
elif p==False:
    print("It is not a panagram")    
                 

        
            
            






           

