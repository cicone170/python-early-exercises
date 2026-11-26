import string

liste_alphabet = []
x = -1
alphabet_low = list(string.ascii_lowercase)
alphabet_up = list(string.ascii_uppercase)
numbers = list(range(0, 10))

# fill terminal
while x != 0:
    print("0:exit")
    print("1:append new terminal")
    print("2:append a specific list")
    x = int(input())
    if x == 1:
        term = input("give the new terminal:")
        liste_alphabet.append(term)
    if x == 2:
        decision = int(input(
            "1:the lowercase alphabet\n2:the uppercase alphabet\n3:numbers 0-9\n"))
        if decision == 1:
            for i in alphabet_low:
                liste_alphabet.append(i)
        if decision == 2:
            for i in alphabet_up:
                liste_alphabet.append(i)
        if decision == 3:
            for i in numbers:
                liste_alphabet.append(str(i))

print(liste_alphabet)

liste_non_terminaux = []
non_term = []
x = int(input("how many 'non-terminaux' do you want:"))

for i in range(x):
    if i == 0:
        print("enter the 'axiome':")
        non_terminaux = "<" + input("") + ">"
        non_term.append(non_terminaux)
        liste_non_terminaux.append(non_terminaux)
        continue
    non_terminaux = "<" + input("give the 'non-terminaux':") + ">"
    non_term.append(non_terminaux)
    decision = int(input("do you want 'membre gauche'?: 1=yes 0=no"))
    pref = ""
    if decision == 1:
        verif = False
        while not verif:
            print("type them from", liste_alphabet)
            pref = input()
            j = 0
            while j != len(pref):
                if pref[j] not in liste_alphabet:
                    break
                j += 1
            if j == len(pref):
                verif = True
            if not verif:
                print("you typed a prefix which contains character not in you terminals")
    decision = int(input("do you want 'membre droit'?: 1=yes 0=no"))
    suff = ""
    if decision == 1:
        verif = False
        while not verif:
            print("type them from", liste_alphabet)
            suff = input()
            j = 0
            while j != len(suff):
                if suff[j] not in liste_alphabet:
                    break
                j += 1
            if j == len(suff):
                verif = True
            if not verif:
                print("you typed a suffix which contains character not in you terminal")
    non_terminaux = pref + non_terminaux + suff
    liste_non_terminaux.append(non_terminaux)

liste_des_regles = []
for i in range(x):
    liste_des_regles.append(liste_non_terminaux[i] + "->")
    regle = "0"
    j = 1
    while regle != "STOP":
        regle = input("give the rule num" + str(j) + " de " + liste_des_regles[i] + "\nif you wanna stop type STOP")
        liste_des_regles[i] = liste_des_regles[i] + regle + "/"
        j += 1
    decision = int(input("do you want epsilon in your rules 1:yes 0:no"))
    if decision == 1:
        liste_des_regles[i] = liste_des_regles[i].removesuffix("/")
    else:
        liste_des_regles[i] = liste_des_regles[i].removesuffix("/STOP/")

print(liste_des_regles)
print(liste_non_terminaux)
path = input("type the path of the file in this format(C:/this/this/this.txt):")
f = open(path, "w")

f.write(str(len(liste_alphabet)))
f.write(" ")
for i in liste_alphabet:
    f.write(i)
    f.write(" ")

f.write("\n")
f.write(str(len(non_term)))
f.write(" ")
for i in non_term:
    f.write(i)
    f.write(" ")
f.write("\n")

for i in liste_des_regles:
    f.write(i)
    f.write("\n")

f.close()