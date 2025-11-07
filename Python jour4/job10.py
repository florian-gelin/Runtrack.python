def nombre_entier(nombre):
   if nombre % 2 == 0:
        return 'nombre est pair'
   else:
        return 'nombre est impair'
   
nombre = -1
while nombre < 0:
    try:
        nombre = int(input("Le nombre choisi est :"))
        if nombre < 0:
            print("Attention, le nombre doit être positif !")
    except ValueError:
        print("Attention, le nombre n'est pas un entier !")
print(nombre_entier (nombre))