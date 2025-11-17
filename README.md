#Prairie verdoyante#:
  #-Creature:
    #(level 1-5)
     #lapin
     #col_vert
     #musaraigne
     #grenouille
     #couleuvre
import random
dico_creature_mnd1_lvl1_5_nom={1:'lapin',2:'col_vert',3:'musaraigne',4:'grenouille',5:'couleuvre'}
dico_creature_mnd1_lvl1_5_pv={'lapin':30,'col_vert':25,'musaraigne':15,'grenouille':10,'couleuvre':20}
dico_creature_mnd1_lvl1_5_dg={'lapin':5,'col_vert':5,'musaraigne':8,'grenouille':6,'couleuvre':10}

#Stats du joueur(évolutives):
  #Pv : 100
  #dégats : 15(de base)/dépend de l'arme
  #Rang d'aventurier : 0
dico_stats_joueur={'pv':100,'degats':15,'rang':0}

def chasser(creature,hp_crea,hp_joueur):
    dgts_crea = dico_creature_mnd1_lvl1_5_dg[creature]
    dgts_joueur = dico_stats_joueur['degats']
    hp_crea=hp_crea - dgts_joueur
    hp_joueur= hp_joueur - dgts_crea
    if hp_joueur <= 0:
        return 'mort',hp_crea, hp_joueur
    if hp_crea <= 0:
        return 'round_gagné',hp_crea, hp_joueur
    return 'creature vivante',hp_crea, hp_joueur


def pres_manche(seed):
    hasard=random.randint(1,5)
    creature=dico_creature_mnd1_lvl1_5_nom[hasard]
    hp_crea=dico_creature_mnd1_lvl1_5_pv[creature]
    dgts_crea=dico_creature_mnd1_lvl1_5_dg[creature]
    hp_joueur=dico_stats_joueur['pv']
    dgts_joueur=dico_stats_joueur['degats']
    rang_joueur=dico_stats_joueur['rang']
    print('Attention ! Un(e) '+str(creature)+' est apparu(e)')
    print('Stats de la créature :')
    print('Points de vie : '+str(hp_crea)+'pv')
    print("Dégats d'attaque : "+str(dgts_crea)+'pv')
    print('Que faites-vous ?')
    print('Chasser la créature : tapez 1')
    print('Ouvrir votre inventaire : tapez 2')
    print('Fuir : tapez 3')
    print('Vos stats :')
    print('Points de vie : ' + str(hp_joueur)+'pv')
    print("Dégats d'attaque : " + str(dgts_joueur)+'pv')
    choix=int(input('Votre choix :'))
    if choix == 1:
        etat, hp_crea, hp_joueur = chasser(creature,hp_crea,hp_joueur)

        if etat == 'mort':
            print("Vous etes mort ! Merci d'avoir joué !")

        elif etat == 'round_gagné':
            print("Bien joué ! Vous avez tué " + str(creature))

        else:
            while etat == 'creature vivante':
                print(str(creature) + " est toujours en vie !")
                print('Stats de la créature :')
                print('Points de vie : ' + str(hp_crea))
                print("Dégats d'attaque : " + str(dgts_crea))
                print('Que faites-vous ?')
                print('Chasser à nouveau la créature : tapez 1')
                print('Ouvrir votre inventaire : tapez 2')
                print('Fuir : tapez 3')
                print('Vos stats :')
                print('Points de vie : ' + str(hp_joueur))
                print("Dégats d'attaque : " + str(dgts_joueur))
                choix = int(input('Votre choix :'))

                if choix == 1:
                    etat, hp_crea, hp_joueur = chasser(creature,hp_crea,hp_joueur)

                    if etat == 'mort':
                        print("Vous êtes mort ! Merci d'avoir joué !")
                        break

                    if etat == 'round_gagné':
                        print("Bien joué ! Vous avez tué " + str(creature))
                        break

                else:
                    break

seed=random.seed(int(input("Seed: ")))
print(pres_manche(seed))
