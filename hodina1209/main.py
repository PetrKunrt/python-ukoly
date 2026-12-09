# Funkce spočítá ciferný součet celkového čísla pomocí řetězce
# **************************************************************
def cf(x):
    x_text = str(x)  # konvertuji integer na string
    soucet = 0
    i = 0
    while i < len(x_text):
        soucet += int(x_text[i])
        i += 1
    return soucet



#hlavní program volá funkci
cislo = int(input("Zadej kladné celé číslo (záporné ukončí ciklus): "))
while cislo >=0:
    print(f"Číslo {cislo} má ciferný součet {cf (cislo)}")
    cislo = int(input("Zadej kladné celé číslo (záporné ukončí ciklus): "))
print("Konec programu")
