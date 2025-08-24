#!/home/makan/Projects/web/repositories/gdriver/.venv/bin/python
#^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# Change the executable if this program has just been used in a 
# machine other than ---> makan

import gsheets
import os

executable = os.path.exists('/home/makan/Projects/web/repositories/gdriver/.venv/bin/python')
if not executable:
    print(
    """
    +++++++++++++++++++++++++++++
    The executable does not exist. 
    Please update it in the file or run this program via python : 

    python gdriver.py
    +++++++++++++++++
    """
    )
    exit()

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
