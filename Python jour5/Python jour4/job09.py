def moyenne_general (note1,note2,note3):
    moyenne = (note1+note2+note3)/3
    print (f'{moyenne}')
    if 15 <= moyenne <= 20:
        return 'Tres bon eleve'
    elif 11 <= moyenne <= 14:
        return 'Bon eleve'
    elif 8 <= moyenne <= 10:
        return 'Eleve moyen'
    elif 0 <= moyenne <= 7:
        return 'Eleve devant faire des efforts'
        
note1 = float(input('Choisissez une note : '))
note2 = float(input('Choisissez une note : '))
note3 = float(input('Choisissez une note : '))
print(moyenne_general(note1,note2,note3))