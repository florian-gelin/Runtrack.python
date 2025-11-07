import string

alphabet_min = string.ascii_lowercase
alphabet_maj = string.ascii_uppercase

def chiffre_cesar(message, decalage):
    nouveau_message = ""
    for lettre in message:
        if lettre in alphabet_min:
            indice = alphabet_min.find(lettre)
            nouveau_message += alphabet_min[(indice + decalage) % 26]
        elif lettre in alphabet_maj:
            indice = alphabet_maj.find(lettre)
            nouveau_message += alphabet_maj[(indice + decalage) % 26]
        else:
            nouveau_message += lettre
    print(nouveau_message)

chiffre_cesar("Ceci est une phrase pour tester le fonctionnement du programme !", 6)
chiffre_cesar("Ceci est une phrase pour tester le fonctionnement du programme !", -6)