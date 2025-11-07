def time_to_text(nombre_entier):
    x = nombre_entier//60
    y = nombre_entier % 60
    print(f'{x} heure(s) et {y} minute(s)')  
time_to_text(int(input('Choisissez un nombre :')))