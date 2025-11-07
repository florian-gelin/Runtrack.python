L = [8, 24,48,2,16]
def multiples(L):
    compteur = 0
    for nombre in L:
        if nombre % 3 == 0:
            compteur +=1
    print (compteur)
multiples(L)