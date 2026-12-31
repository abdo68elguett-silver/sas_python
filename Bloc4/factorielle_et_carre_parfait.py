def factorielle(n):
    facto =1
    while (n > 1) :
        
        facto = facto * n
        n = n- 1
         
    return facto    

print(factorielle(0))
print(factorielle(5))

def est_carre_parfait(x):
    while x % x == 0:
        return True
    else:
        return False

print(est_carre_parfait(49))
