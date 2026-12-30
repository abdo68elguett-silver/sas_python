firstnumber = int(input("Entrez le premier nombre : "))
secondnumber = int(input("Entrez le deuxième nombre : "))



if firstnumber < 0 and secondnumber < 0 or firstnumber > 0 and secondnumber > 0:
    print("Le produit est positif")
elif firstnumber < 0 and secondnumber > 0 or firstnumber > 0 and secondnumber < 0:
    print("Le produit est négatif")

else:
    print("Le produit est nul")    