"""
3.1 Feladat
Írj egy programot, amely tartalmaz egy 'harommal_oszthatok' nevű függvényt, amely a paraméterként átvett listában megvizsgálja, hogy hány darab hárommal osztható szám van, és ezzel az értékkel tér vissza! A program tartalmazza a függvény hívását is!
"""
def harommal_oszthatok(nums):
    darab = 0
    for i in nums:
        if i % 3 == 0:
            darab += 1
    return darab
mylist = [1, 3, 6, 9, 2, 12]
print(harommal_oszthatok(mylist))