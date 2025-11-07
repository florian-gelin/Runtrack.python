N = int(input("Saisissez le nombre initial : "))
for i in range (1,N+1):
    print(f'La table de multiplication de {i} :')
    f = 1
    while f <= 10:
        print(f'{i} x {f} = {i*f}') 
        f+=1
