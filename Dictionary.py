foods={"apple":"a juicy red fruit","mango":"a soft yellow fruit","carrot":"crunchy orange vegetable"}
foods["onion"]="a layered purple vegetable"

for food in foods:
    print(food)

for value in foods.values():
    print(value)

for key,value in foods.items():
    print(f"{key}:{value}")

car={"brand":"Toyota","model":"Fortuner","year":2022}

car["colour"]="Black"
car["year"]=2024
car["mileage"]=650
car.pop("mileage")
for key,value in car.items():
    print(f"{key}:{value}")

for i in car:
    if i=="email":
        print("The key, email is in the dictionary")
    else:
        print("email is not in the dictionary")   

marks={"Math":80,"English":75,"Science":90,"Computer":95}
total=0
for value in marks.values():
    total=total+value

print(total)
print(total/4)
