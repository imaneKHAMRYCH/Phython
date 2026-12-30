prix_compteur=float(input("entrer le prix "))
Heure=int(input("entrer l'heure"))
if Heure >=20 or Heure <=6 :
        prix_payer=prix_compteur*1.5
        if(prix_payer>0):
              print(f" prix a payer est {prix_payer:.2f}")
        else: 
            print ( " le prix est incorrect")    
else:
     print(f"le prix a payer est {prix_compteur:.2f} DH")

