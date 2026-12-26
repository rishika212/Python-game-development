numbers={}

sentence=str(input("Enter a number or list of numbers"))

for digit in sentence:
     if digit.isdigit():
        if digit in numbers:
            numbers[digit]=numbers[digit]+1
        else:
            numbers[digit]=1

p=False

if len(numbers)==10:
    for values in numbers.values():
        if values>0:
            p=True
        else:
            p=False

if p==True:
    print("It is a number pangram")
elif p==False:
    print("It is not a number pangram")

