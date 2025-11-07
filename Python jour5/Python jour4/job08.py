def aliments (type,saison):
    if type == 'fruits' and saison == 'hiver':
        return 'orange, mandarine et kiwi'
    elif type == 'fruits' and saison == 'ete':
        return 'Poire, fraise, cassis'
    elif type == 'legumes' and saison == 'hiver':
        return 'carotte, topinambour, endive'
    elif type == 'legumes' and saison == 'ete':
        return 'artichaut, aubergine,navet'
type = input("Choisissez un type d'aliment :")
saison = input("Choisissez une saison :")
print(aliments(type,saison))