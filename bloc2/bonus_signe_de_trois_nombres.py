a=int(input("entrer  le nombre a "))
b=int(input("entrer le nombre b"))
c=int(input("entrer le nombre c"))

L=[a,b,c]
print(L)

N=0
i=0
for i in range(len(L)):
    if(L[i]!=0 ): 
        if(L[i]<0):N+=1
        else : continue 
    else: 
        print("le produit est null ")
        break

        
if(N%2==1 ):
    print("le produit est négatif" )        
if(N%2==0  and i!=0):
    print("le produit est positif")    
 