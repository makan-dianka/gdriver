#!/home/makan/Projects/web/repositories/gdriver/.venv/bin/python

import gsheets

def user_input():
    print("""
    Feuilles:
        #1
        #2
        #3
        #4
        #0 (help)
        """)

    user_input = input("Séléctionner une feuille: ")
    gsheets.add_row(user_input)



if __name__ == "__main__":
    user_input()
    check_point = True

    while check_point:
        inp = input('Voulez-vous ajouter encore ? [o/N] ')
        if inp.lower() in ['oui', 'o', 'yes', 'y']:
            user_input()
        else:
            print("Fin de l'ajout. Bye!")
            check_point = False
