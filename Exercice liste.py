L = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50]
total = 0
for i in range (len(L)) :
    print(L[i])
for j in range (len(L)):
    total += L[j]
    
j = total/len (L)
print(j)
for k in range (len(L)):
    if k % 2 == 0:
        print('Le nombres est paires')
    else:
        print('Le nombre est impaire')

L = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50]
for l in range (len(L)):
    print(l*10) 

min = L[0]
max = L[0]
for m in range (len(L)):
    if min > L[m]:
        min = L[m] 
    elif max < L[m]:
        max = L[m]
print(min,max)

nombre = 0
for n in range (len(L)):
    if L[n] == 25:
        nombre += 1
print(nombre)

for o in range (len(L)):
    print(o*5) 

for p in range(len(L) - 1, -1, -1):
    if L[p] < 20:
        L.pop(p)
print(L)

print(L[::-1])

