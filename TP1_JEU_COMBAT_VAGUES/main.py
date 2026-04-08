from random import randint
from db_init import liste_persos, liste_equipes, liste_monstres

def nombre_valide(nb,min,max):
        try:
            nb = int(nb)
            if min <= nb <= max:
                return True
            else:
                return False
        except ValueError:
            False

#afficher le menu
def menu():
    titre = "Monstrueux"
    commentaire_titre = "monstrueusement gore" 

    print("-"*50)
    print(titre.center(50))
    print("-"*50)
    print(commentaire_titre)
    #afficher les options du menu
    print("1. Nouvelle partie")
    print("2. Afficher les meilleurs scores")
    print("3. Quitter le jeu")
    choix()

#options du menu
def choix():
    #demander au joueur choix
    choix1 = input("Qu'elle est ton choix : ")
    #vérifier si choix valide 
    if nombre_valide(choix1,1,3):
        choix1=int(choix1)
    else:
        #choix non valide alors afficher message d'erreur 
        print("Sélectionnez un choix valide")
        #redemander
        choix()
    #choix valide alors appliquer choix 
    if choix1 == 1:
        start()
    if choix1 == 2:
        score()
    if choix1 == 3:
        quitter()

        


#lancer la partie 
def afficher_persos(persos_dispo):
    #initialiser db
    print("Choissisez vos personages ! ")
    for p in persos_dispo :
        print(f"{p["id"]}. {p["nom"]}. {p["ATK"]}. {p["DEF"]}. {p["PV"]}")

def choisir_personnage(persos_dispo):
    afficher_persos(persos_dispo)
    choix_persos =input("Choissisez votre équipe :")
    #demander le choix du joueur
          #vérfier si choix valide 
        #choix invalide alors message d'erreur, reposer la question 
        #choix valide 
    if nombre_valide(choix_persos,1,10):
        choix_persos = int(choix_persos)
    else:
        print("")
        print("Entrez une réponse valide.")
        choisir_personnage()
    
    for p in persos_dispo:
        if p ["id"] == choix_persos:
            return p
    


    

    #afficher persos avec leurs stats 
       
    

    #afficher l'équipe et leurs stats 

    print choix_persos
    #demander nom équipe
    name_equipe = input("quel est le nom de votre équipe ? : ")
   


   def start():
    persos_dispo = list(liste_persos.find({}))
    equipe = []
   #demander pseudo
    pseudo = input("quel est ton nom : ")

    i=0
    while i<3:
        perso=choisir_personnage(persos_dispo)
    #demander si joueur prêt o/n
    #vérifier si choix valide 
    #lancer première vague 
    #afficher n°vague
  

    def atk()
        #choix aléatoire du monstre
    #afficher le monstre
    #choix perso qui attaque 
    #vérifier si choix valide
        #invaide afficher message d'erreur 
        #valide attaquer (faire des dégats)
    #afficher message d'attaque
    #retirer pv au monstre
    #afficher pv monstre après attaque

    def atk_ennemi()
 

    #monstre choix perso aléatoire ATK
    #retirer pv perso
    #afficher pv perso après ATK





    
#choisir mon nom de joueur
def username():
    print("Entrez votre nom de joueur :")
    nom = input()
def quitter():
    quit
def main():
    menu()

main()
