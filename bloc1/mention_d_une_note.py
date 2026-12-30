note=float(input(" entrer une note "))
if(16 <= note<=20):
    print(" la mention est Trés Bien  ")
elif (14 <=note< 16):
    print("la mention est Bien ")
elif( 12<= note<14):
    print("la mention est Assez bien ")
elif(10<= note<12):
    print(" la mention est passable ")
elif(0<=note<10):
    print("Non admis") 
else:
    print(" note Invalide ")               