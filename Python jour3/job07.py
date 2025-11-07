lettre = 'abcdefghijklmnopqrstuvwxyz'
for i in range (1,35,2):
    if i > len (lettre):
        print(f"{lettre}{lettre[0:i-len(lettre)]}")
    else:
        print(lettre[0:i])