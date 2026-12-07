import time
import os

def parler(texte):
    os.system(f'termux-tts-speak "{texte}"')

print("sylvain")
parler("sylvain")
print("je suis sylvain les gentil hacker")
parler("je suis sylvain le gentil hacker")

nom = "sylvain"
surnom = "lvain"

print("mon nom est", nom, "et mon surnom", surnom)
parler(f"mon nom est {nom} et mon surnom {surnom}")

parler("quel est ton surnom ?")
surnom = input("quel est ton surnom ?: ")
print("mon surnom est", surnom)
parler(f"mon surnom est {surnom}")

parler("quel est ton age ?")
age = int(input("quel est ton age?: "))
if age >= 18:
    print("t'es majeur")
    parler("t'es majeur")
    mdp = ""
    while mdp != "sylvain123":
        parler("quel est ton code secret ?")
        mdp = input("my secret code is:")
        if mdp != "sylvain123":
            print("mauvais code, recommence")
            parler("mauvais code, recommence")
    print("acce autorise")
    parler("acces autorise")

    # C'EST ICI QUE TU VOULAIS L'AJOUTER, APRES LE CODE SECRET
    print(f"Salut {nom} ! Bienvenue dans ton programme secret !")
    parler(f"Salut {nom} ! Bienvenue dans ton programme secret !")
    compteur = 0

    while True:
        parler("Tu veux coder, decoder ou quitter ? Tape 1, 2 ou 3")
        choix = input("Tu veux coder (1) ou decoder (2) ou quitter (3) ? : ")

        if choix == "3":
            print(f"A bientot ! Tu as fait {compteur} messages ce soir !")
            parler(f"A bientot ! Tu as fait {compteur} messages ce soir !")
            break

        parler("Ecris ton message")
        message = input("Ecris ton message : ")

        if choix == "1":
            code = "".join([c if c == " " else chr(ord(c)-1) for c in message])
            code = code[::-1]
            print("Je code...")
            parler("Je code ton message secret, regarde l'écran")
        else:
            code = "".join([c if c == " " else chr(ord(c)+1) for c in message])
            code = code[::-1]
            print("Je decode...")
            parler("Je decode ton message secret, regarde l'écran")

        for lettre in code:
            print(lettre, end="", flush=True)
            time.sleep(0.2)
        compteur = compteur + 1
        print(f"\nBravo ! Fini ! Tu as deja fait {compteur} messages !")
        parler(f"Bravo ! Fini ! Tu as deja fait {compteur} messages !")

else:
    print("t'es mineur, entree interdite !")
    parler("t'es mineur, entree interdite !")
