def draw_ligne(width, height, i):
    ligne = ""
    ligne += "|"
    if i != 0 and i != height-1:
        for j in range(width-2):
            ligne+= " "
    else:
        for j in range(width-2):
            ligne+= "-"
    ligne+= "|"
    print(ligne)

def draw_rectangle(width, height):
    for i in range(height):
        draw_ligne(width, height, i)

draw_rectangle(10,3)