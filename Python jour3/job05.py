for nombre_premiers in range (1,1001):
        for i in range (2, nombre_premiers):
            if nombre_premiers % i == 0:
                break
        else:
            print(f'{nombre_premiers} est un nombre premiers')