article =input(print("entrer l'article acheté :"))
prix=float(input(print("entrer le prix ")))
quantite=int(input(print("entrer la quantite des articles ")))
prix_total=prix*quantite
Remise = prix_total *10 / 100
prix_payer=prix_total-Remise
print(f"le person a acheté {quantite} de {article} , ce que je dois retenir est {Remise} DH et ce qu'il doit payer est {prix_payer} DH ")
