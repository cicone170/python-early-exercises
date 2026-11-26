nombre_de_sommet=int(input("donner le nombre de sommet:"))

graphe=[]
liste=[]
connexe=[0*i for i in range(nombre_de_sommet)]
verif=[i//i for i in range(1,nombre_de_sommet+1)]

for i in range(0,nombre_de_sommet):
    for j in range(0,nombre_de_sommet):
        liste.append(0)
    graphe.append(liste)
    liste=[]
n=1
for i in range(0,nombre_de_sommet-1):
    for j in range(n,nombre_de_sommet):
        print("[", i+1, "]-[", j+1, "]:")
        num = int(input())
        graphe[i][j]=num
        graphe[j][i] = graphe[i][j]
    n+=1
n=0
connexe[0]=1
temporaire=[0]
iteration=0
occurence=[0]
while(temporaire!=[] and iteration<=nombre_de_sommet):
    i=temporaire[0]
    for j in range(0,nombre_de_sommet):
        if(i==j):
            continue
        else:
            if(graphe[i][j]==1):
                connexe[j]=1
            if(graphe[i][j]==1 and j not in temporaire and j not in occurence):
                temporaire.append(j)
                occurence.append(j)
    print(temporaire)
    temporaire.pop(0)
    iteration+=1
print(connexe)
if(connexe==verif):
    print("le graphe est connexe")
else:print("le graphe n'est pas connexe")