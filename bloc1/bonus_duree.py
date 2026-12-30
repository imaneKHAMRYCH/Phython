duree=int(input(print("entrer une durée " )))
heure=duree//3600
minute =(duree%3600)//60
seconde =(duree%3600)%60
print(f"la duree est {heure} h  {minute} min {seconde} s")