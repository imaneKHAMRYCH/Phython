n=int(input("entrer le nombre de départ"))
i=n
count=0
max=0
while(i!=1):#6 Mmax= c=1 i=3 
                     #
    if(i>max): max=i 
    count+=1
    if(i%2==0):
        i=i/2
    else:
        i=i*3+1
        
        


print(f"{count}  etapes,maximun {max}")