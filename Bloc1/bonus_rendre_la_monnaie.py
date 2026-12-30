montant = int(input("entrez le Monnaie : "))

monnaie_50 = montant // 50
montant = montant % 50

monnaie_20 = montant // 20
montant = montant % 20

monnaie_10 = montant // 10
montant = montant % 10



monnaie_5 = montant // 5
montant = montant % 5

monnaie_2 = montant // 2
montant = montant % 2

monnaie_1 = montant 

print(f"Monnaie à rendre : {montant}")
print(f"Billets de 50 : {monnaie_50}")
print(f"Billets de 20 : {monnaie_20}")
print(f"Billets de 10 : {monnaie_10}")
print(f"Billets de 5 : {monnaie_5}")
print(f"Billets de 1 : {monnaie_1}")
