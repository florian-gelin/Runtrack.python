nombre = int(input('Choisissez un nombre entre 0 et 100 :'))
for nombre in range (0,101):
    if nombre != 26 and nombre != 37 and nombre != 88:
        print(f'{nombre}')