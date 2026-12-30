prix_compteur = float(input("entrez le prix au compteur : "))
heure = int(input("entrez l’heure, un nombre entier de 0 à 23 : "))

if prix_compteur < 0 or heure < 0 or heure > 23:
    print("erreur")

elif (heure >= 20 and heure <= 23 and heure >=0 and heure < 6):
    print(f"À payer : {prix_compteur*1.5:.2f} DH")

elif (heure < 20 and heure >= 6 ):
    print(f"À payer : {prix_compteur:.2f} DH")
