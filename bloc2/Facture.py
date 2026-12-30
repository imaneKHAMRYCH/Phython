Volume=int(input("entrer le volume en m³:"))
if(Volume>20):
     prix_payer=6*2+14*5+(Volume-20)*8
     print(f'le prix a payer est {prix_payer}')
elif(0<Volume<=6):
     prix_payer=Volume*2
     print(f'le prix a payer est {prix_payer}')
elif(6<Volume<=20):
     prix_payer=6*2+Volume*5
     print(f'le prix a payer est {prix_payer}')
else:
     print("le Volume n'est pas validé")     
 