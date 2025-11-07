nombres_listes = [22.4,4.0,16.22,9.10,11.00,12.22,14.20,5.20,17.50]
longueur = len(nombres_listes)
L = []
for i in range(longueur):
  calculateur = int(nombres_listes[i])
  L.append (calculateur)

for i in range(len(L)): 
    for j in range(i+1, len(L)): 
        if L[i] > L[j]: 
            L[i], L[j] = L[j], L[i]
print(L)