def Factorielle(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return(fact)    
print(Factorielle(3))

def est_carre_parfait(nombre):
    i=0
    V=False
    while(i<nombre):
        if i**2==nombre:
            V=True
            break
        else:
            i+=1

    return V

print(est_carre_parfait(49))