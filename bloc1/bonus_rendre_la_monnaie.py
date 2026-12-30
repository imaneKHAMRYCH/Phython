monnaie_rendre=int(input(print("entrer un entier")))
Billets_50=monnaie_rendre // 50
Billets_20=(monnaie_rendre%50)//20
Billets_10=((monnaie_rendre%50)%20)//10
Piece_5=(((monnaie_rendre%50)%20)%10)//5
Piece_2=((((monnaie_rendre%50)%20)%10)%5)//2
Piece_1=((((monnaie_rendre%50)%20)%10)%5)%2
print(f"{monnaie_rendre} DH contient {Billets_50} de billets de 50 DH ,{Billets_20} de billets de 20 DH, {Billets_10} de billets 10 DH,{Piece_5} de pieces 5 DH ,{Piece_2} de pieces 2 ET {Piece_1} DE piece 1")

