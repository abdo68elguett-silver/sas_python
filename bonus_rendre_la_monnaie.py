montant = int(input("entrez le Monnaie : "))

monnaie_50 = montant // 50
monnaie_20 = (montant % 50) // 20
monnaie_10 = (((montant % 50)) % 20 ) // 10
monnaie_5 = ((((montant % 50)) % 20 ) % 10) // 5
monnaie_1 = (((((montant % 50)) % 20 ) % 10) % 5) // 1

print(f"Monnaie à rendre : {montant}")
print(f"Billets de 50 : {monnaie_50}")
print(f"Billets de 20 : {monnaie_20}")
print(f"Billets de 10 : {monnaie_10}")
print(f"Billets de 5 : {monnaie_5}")
print(f"Billets de 1 : {monnaie_1}")
