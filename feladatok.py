def feladat1():
    szam=0
    while szam<10 or szam>100:
        szam=int(input("Kétjegyű egész szám: "))
    else:
        print("Kétjegyű egész szám!")


import random
def feladat2():
    i=0
    negativ=0
    lista=[]
    while(i<10):
        szam=random.randint(-30, 5) 
        lista.append(szam)
        if szam<0:
            negativ+=1
        i+=1
    print(lista)
    print(f"A számok között {negativ} negatív szám van!")

def feladat3(szoveg):
    i=0
    

        
        
    


def feladat4():
    lista=[]
    szo=str(input("Szó: "))
    while szo!="@":
        szo=str(input("Szó: "))
        lista.append(szo)
    return lista


def feladat5(lista):
    i=0
    ot=0
    while i<len(lista):
        if len(lista[i])==5:
           ot+=1
        i+=1
    print(f"Ennyi öt betűs szó van: {ot}")

    



    