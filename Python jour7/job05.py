def gardien_phare(nb_marches, hauteur):
    hauteur_m = hauteur / 100
    distance = round(nb_marches * hauteur_m * 70,2)
    print(f"Pour {nb_marches} marches de {hauteur} cm, le gardien parcourt {distance} m par semaine.")

gardien_phare(int(input("Choisissez le nombres de marche :")), 21.24)