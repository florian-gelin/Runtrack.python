def draw_ligne_triangle(height, i):
    ligne = ""
    for j in range(0, height-i):
        ligne+= " "
    ligne+= "/"
    if i == height-1 :
        for k in range(i*2):
            ligne+= "_"
    else:
        for k in range(i*2):
            ligne+= " "
    ligne+="\\"
    for j in range(0, height-i):
        ligne+= " "
    print(ligne)

def draw_triangle(height):
    for i in range(height):
        draw_ligne_triangle(height, i)

draw_triangle(5)