Total=0
for i in range(10):
    Total+=i
    print('le tour :',i,'le total est :',Total )

   
 
 
a=1
while(a<=10):
    if(a==8): break
    if(a==4): 
        a=a+1
        continue 
    print(f"le nombre : {a}")
    a=a+1
 
while True :
    mot=input("entrer un mot ")
    if mot=="Stop":
        break
    else:
         continue
     
