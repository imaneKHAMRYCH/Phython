a=int(input("entrer le premier  entier "))
b=int(input("entrer la deuxieme entier  "))
if(a>0 and b>0):
    print ("le produit est positif")
elif ((a>0 and b<0)or(b>0 and a<0)):
    print("le produit est négatif ") 
else:
    print("le produit est null")         