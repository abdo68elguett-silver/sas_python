article = input("entrez Article : ")
prix = float(input("entrez Prix: "))
quantite = int(input("entrez Quantité: "))
remise = float(input("entrez Remise: "))

Total = quantite * prix
Remisefinal = Total * remise/100
payer = Total - Remisefinal

print(f"Total: {Total:.2f} DH")
print(f"Remise : {Remisefinal:.2f} DH")
print(f"À payer : {payer:.2f} DH")