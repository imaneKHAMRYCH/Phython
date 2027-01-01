def prix_course(compteur,heure):
    if (heure)>=20 or (heure)<=6  :
        prix_payer=compteur*1.5
    else:
        prix_payer=compteur
    return(prix_payer)  
    
 
assert prix_course(10,20)==15
assert prix_course(10,5)==15

print("ok le compteur va augmenté ")

 