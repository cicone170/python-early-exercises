# Strongly connected graph checker (directed graph, adjacency matrix).
# A directed graph is strongly connected if node 0 can reach every node,
# and every node can reach node 0.
# Type the number of nodes, then 1 if there is an arrow from the first node
# to the second one, or 0 if there is not.

nombre_de_sommet = int(input("donner le nombre de sommet:"))


graphe = []
for i in range(nombre_de_sommet):
    ligne = []
    for j in range(nombre_de_sommet):
        if i == j:
            ligne.append(0)
        else:
            print("[", i + 1, "]->[", j + 1, "]")
            ligne.append(int(input()))
    graphe.append(ligne)


suc = [0] * nombre_de_sommet
pred = [0] * nombre_de_sommet
suc[0] = 1
pred[0] = 1
verif = [1] * nombre_de_sommet


temp_suc = [0]
while temp_suc != []:
    i = temp_suc.pop(0)
    for j in range(nombre_de_sommet):
        if graphe[i][j] == 1 and suc[j] == 0:
            suc[j] = 1
            temp_suc.append(j)
    print("temp suc", temp_suc)


temp_pred = [0]
while temp_pred != []:
    j = temp_pred.pop(0)
    for i in range(nombre_de_sommet):
        if graphe[i][j] == 1 and pred[i] == 0:
            pred[i] = 1
            temp_pred.append(i)
    print("temp pred", temp_pred)

if suc == verif and pred == verif:
    print("le graphe est fortement connexe")
else:
    print("le graphe n'est pas fortement connexe")