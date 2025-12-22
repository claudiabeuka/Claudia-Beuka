# tabla de joc 3x3
tabla = [
    [".", ".", "."],
    [".", ".", "."],
    [".", ".", "."]
]

nr_linii = len(tabla)
nr_coloane = len(tabla[0])
def afiseaza(tabla):
    for i in range(nr_linii):
        for j in range(nr_coloane):
            print(tabla[i][j], end=" ")
        print()
    print()
def citeste_mutare(tabla, jucator):
    print(f"{jucator} alegeti coordonatele (0, 1, 2):")
    coordinate_valide = False
    while coordinate_valide == False:
        linia = int(input("linie: "))
        coloana = int(input("coloana: "))
        if 0 <= linia < nr_linii and 0 <= coloana < nr_coloane:
            if tabla[linia][coloana] == ".":
                coordinate_valide = True
            else:
                print("Pozitia este ocupata")
        else:
            print("Coordonate invalide")

    return linia, coloana
def stare_joc(tabla):
    for i in range(3):
        if tabla[i][0] == tabla[i][1] and tabla[i][1] == tabla[i][2] and tabla[i][0] != ".":
            return tabla[i][0]

    for j in range(3):
        if tabla[0][j] == tabla[1][j] and tabla[1][j] == tabla[2][j] and tabla[0][j] != ".":
            return tabla[0][j]

    if tabla[0][0] == tabla[1][1] and tabla[1][1] == tabla[2][2] and tabla[0][0] != ".":
        return tabla[0][0]

    if tabla[0][2] == tabla[1][1] and tabla[1][1] == tabla[2][0] and tabla[0][2] != ".":
        return tabla[0][2]

    for i in range(3):
        for j in range(3):
            if tabla[i][j] == ".":
                return "CONTINUA"

    return "EGAL"
joc_terminat = False
jucator = "X"
while joc_terminat == False:
    afiseaza(tabla)
    linie, coloana = citeste_mutare(tabla, jucator)
    tabla[linie][coloana] = jucator
    rezultat = stare_joc(tabla)
    if rezultat != "CONTINUA":
        joc_terminat = True
    else:
        if jucator == "X":
            jucator = "O"
        else:
            jucator = "X"
afiseaza(tabla)
if rezultat == "X":
    print("A castigat X")
elif rezultat == "O":
    print("A castigat O")
else:
    print("Egal")
