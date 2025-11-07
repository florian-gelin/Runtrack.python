import threading
import time
import random

def boom():
    global repondu
    if not repondu:
        print("BOOM ! Tu as perdu cette manche.")

dictionnaire = ["travail", "maison", "ordinateur", "stylo", "chaise","table", "fenêtre", "porte", "livre", "voiture","chat","chien","cheval","loup","renard","souris","oiseau","poisson","papillon","tortue"]


def joueur(syllabe):
    global repondu
    mot = input("Choisis un mot contenant la syllabe : ").lower()
    print("Les 3 premières lettres de ton mot :", mot[:3])
    if syllabe in mot and mot in dictionnaire:
        repondu = True
        print("Gagné !")
    elif mot not in dictionnaire:
        print("Ce mot n'existe pas dans le dictionnaire.")
    else:
        print("Mot incorrect.")

score = 0
manches = 5

def timer(s):
    for i in range(s, 0, -1):
        print(i)
        time.sleep(1)

print("Mots disponibles dans le dictionnaire :")
print(", ".join(dictionnaire))

t_timer = threading.Thread(target=timer, args=[5])
t_timer.start()
t_timer.join()
print('START !')

for manche in range(1, manches + 1):
    print(f"\n Manche {manche}")
    repondu = False

    mot_source = random.choice(dictionnaire)
    if len(mot_source) >= 3:
        start = random.randint(0, len(mot_source) - 3)
        syllabe = mot_source[start:start+3]
    else:
        syllabe = mot_source
    print(f"Syllabe imposée : {syllabe}")

    t_boom = threading.Timer(60.0,boom)
    t_boom.start()

    joueur(syllabe)

    if repondu:
        t_boom.cancel()
        score += 1
        print(f"Score actuel : {score}/{manche}")

    time.sleep(1)

print(f"\nFin du jeu ! Ton score final : {score}/{manches}")
if score == manches:
    print("Parfait ! Tu as gagné toutes les manches !")
elif score >= manches // 2:
    print("Bien joué !")
else:
    print("Tu peux t'améliorer, réessaie !")