def mot_inversé(un_string):
    chaine = ""
    for i in un_string:
        chaine = i + chaine
    return chaine
un_string = input('Choisssez un mot :')
print(mot_inversé(un_string))