a = float(input('Choisissez un nombre :'))
b = float(input('Choisissez un nombre :'))
c = float(input('Choisissez un nombre :'))
liste_longueurs = []
liste_longueurs.append(a)
liste_longueurs.append(b)
liste_longueurs.append(c)
liste_longueurs.sort()
if liste_longueurs[0] + liste_longueurs[1] > liste_longueurs[2]:
    print("Ce triangle est constructible")
    if round(liste_longueurs[0]**2 + liste_longueurs[1]**2) == round(liste_longueurs[2]**2):
        print(f'Le triangle est rectangle')
    if liste_longueurs[0] == liste_longueurs[1] or liste_longueurs[1] == liste_longueurs[2] or liste_longueurs[2] == liste_longueurs[0]:
        print(f'Le triangle est isocele')
    if liste_longueurs[0] == liste_longueurs[1] and liste_longueurs[1] == liste_longueurs[2]:
        print(f'Le triangle est equilateral')
elif liste_longueurs[0] != liste_longueurs[1] and liste_longueurs[1] != liste_longueurs[2] and liste_longueurs[0] != liste_longueurs[2]:
        print(f'Le triangle est quelconque') 
else:
    print(f'Le triangle ne peut etre construit')
    