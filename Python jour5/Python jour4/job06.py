def nombre_aleatoire(nombre):
    if nombre > 0:
        return'positif'
    elif nombre < 0:
         return'negatif'
nombre = int(input('Choisissez un nombre:'))
print(nombre_aleatoire(nombre))