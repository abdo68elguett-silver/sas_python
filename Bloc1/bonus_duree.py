duree_second = int(input("entrez Durée en secondes : "))

duree_heure = duree_second // 3600
duree_min = (duree_second % 3600) // 60
duree_sec = duree_second % 60

print(f"Durée en secondes : {duree_second}")
print(f"{duree_heure} h {duree_min} min {duree_sec} s")


