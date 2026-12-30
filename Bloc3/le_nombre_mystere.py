ns = 37
n = 0
attempt = 0
while (n != ns):
    n = int(input("entrez votre attempt: "))
    attempt = attempt + 1
    if ns < n :
        print("Trop grand")
    elif ns > n :
        print("Trop petit")
    elif ns == n :
        print(f"Bravo, trouvé en {attempt} essais")
                         