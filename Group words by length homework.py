words=["happy","amazing","flower","ball","plan","grass","ocean","lovely","talking","walking","beach"]

def lengthbywords(words):
    wording={}
    for word in words:
        length=len(word)
        if length not in wording:
            wording[length]=[]
        wording[length].append(word)
    return wording

a=lengthbywords(words)
print(a)
