n = int(input("entrez un numéro : "))
i = 0
multi = 0
print(f"table of : {n}")
for i in range(1, 11):
    multi = n * i
    print(f"{n} x {i} = {multi}")
    
