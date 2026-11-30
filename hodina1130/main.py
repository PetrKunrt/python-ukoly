
def cifra_na_znak_hd (hodnota):
    if hodnota < 0 and hodnota<=9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    else:
        return "?"

def cifra_na_znak_bin(hodnota):
    V = ""
    while vysledek > 0:
        vysledek = hodnota // 2
        zbytek = vysledek % 2
        V = str(zbytek) + V

volba = input("Na jakou soustavu chceš převézt [bin, hd]")
if volba == "bin":
    cifra_na_znak_bin()
elif volba == "hd":
    cifra_na_znak_hd()