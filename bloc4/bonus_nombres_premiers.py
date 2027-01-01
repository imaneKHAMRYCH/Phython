def est_premier(n):
    V=True
    for i in range(2,(n//2)+1):
        if(n%i==0):
            V=False
            break
        else  : continue
    return V    

T=est_premier(45)
print(T)
print(est_premier(3))
print(est_premier(5))
print(est_premier(7))

