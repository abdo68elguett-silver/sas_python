def factorielle(n):
    facto =1
    while (n > 1) :
        
        facto = facto * n
        n = n- 1
         
    return facto    

print(factorielle(0))
print(factorielle(5))

def est_carre_parfait(n):
    counter =0
    m=0
    if n==0:
        return True
    while m<n:
        counter+= 1
        m=counter**2
        if n==m:
            return True
        else:
            continue
    return False

f = est_carre_parfait(5)
print(f)
a = est_carre_parfait(0)
print(a)
