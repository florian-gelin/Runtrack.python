mot = input("Choisissez un mot : ")
nombre_e = 0
for lettre in mot:
    if lettre == 'e':
        nombre_e+=1
if nombre_e > 0:
    print(f"Il y a bien ({nombre_e}) fois un e")
else:
    print(f"Pas de e dans le mot {mot}")