import random
liste_notes = []
for i in range(8):
    liste_notes.append(random.randint(0, 100))
print(f"Liste de départ : {liste_notes}")

def note_maths(liste):
    nouvelle_liste = []
    for note in liste:
        multiple = note
        while multiple % 5 != 0:
            multiple +=1
        if multiple - note > 2:
            nouvelle_liste.append(note)
        else:
            nouvelle_liste.append(multiple)
    return nouvelle_liste
print(f"Liste d'arrivée : {note_maths(liste_notes)}")