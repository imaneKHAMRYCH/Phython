i=0
while(True):
    A=int(input("entrer un nombre :"))
    if(A<37):
        print("trop petit :")
        i+=1
    elif(A>37):
        print("plus grand ") 
        i+=1
    else:
        i+=1
        break 




print(f"Bravo, trouvé en {i} essais")       
