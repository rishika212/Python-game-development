letters={}
sentence=str(input("Enter a sentence or a word"))

for char in sentence:
    if char.isalpha():
        if char in letters:  
            letters[char]=letters[char]+1
        else:
            letters[char]=1

for key,value in letters.items():
    print(f"{key}:{value}")                       