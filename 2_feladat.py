"""
2. Feladat
Írj egy programot, amely tartalmaz egy 'paros_e' nevű függvényt, amely True értékkel tér vissza, ha a paraméterként átvett listaelemek (egész számok) között van páros, ellenkező esetben a visszatérési érték False! A program tartalmazza a függvény hívását is!
"""
def paros_e(nums):
    for szam in nums:
        if szam % 2 == 0:
            return "True"
    return "False"
mylist = [1, 3, 4, 6, 7]
print(paros_e(mylist))