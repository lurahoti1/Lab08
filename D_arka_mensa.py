kategori = input("Kategori: ").lower()
sasia = int(input("Sasia: "))
karte = input("Ke karte studenti? (po/jo): ").lower()

match kategori:
    case "supa": cmimi = 120
    case "sallate": cmimi = 150
    case "pasta": cmimi = 220
    case "embelsire": cmimi = 180
    case _: 
        print("Kategori e pavlefshme")
        exit()

nenshuma = cmimi * sasia
zbritje = 0

if karte == "po":
    zbritje += 10
if sasia >= 5:
    zbritje += 5

vlera_zbritje = (zbritje / 100) * nenshuma
totali = round(nenshuma - vlera_zbritje, 2)

print("\n------------------------------")
print(f"Artikulli: {kategori} ({cmimi} Lek)")
print(f"Sasia: {sasia}")
print(f"Zbritje totale: {zbritje}% (Vlera: {round(vlera_zbritje, 2)} Lek)")
print(f"Nën-total: {round(nenshuma, 2)} Lek")
print(f"Totali: {totali} Lek")
