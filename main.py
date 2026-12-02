# program pro práci s teplotami
#******************************

# funkce výpočet průměrné teploty za celé období
def prumerna_hodnota(seznam):
    i= 0    # proměná, která vybírá konkrétní prvek (index)
    soucet = 0
    pocet = len(seznam)
    while i < pocet:  # funkce le vrací počet prvků seznamu
        soucet += seznam[i]
        i += 1
    return soucet / pocet


# hlavní program
teploty = [8, 3.4, 7, -1.2, 8.6, 4, -3.8]
print(f"Průměrná teplota je {prumerna_hodnota(teploty)}")
teploty2 = [1, 3.9, 15, -1.2, -4.6, 13, 4.8]
print(f"Průměrná teplota je {prumerna_hodnota(teploty2)}")