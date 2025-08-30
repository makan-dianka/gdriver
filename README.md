# Automatisation de google sheets

### Pre-requis
Ce projet requiert python3

### Installation
- git clone git@github.com:makan-dianka/gdriver.git
- cd gdriver

Créer et activer l'environnement virtuelle puis installer les indépendance

- python3 -m venv .venv
- . .venv/bin/activate
- pip install --upgrade pip
- pip install -r requirements.txt


## Mettre en place le fichier de conf
Créer un fichier ```conf.json``` puis ajouter et adapter les structure suivant

- touch conf.json

Contenu de fichier ```conf.json```

```json
{
    "feuilles" : {
        "1" : {
            "sheet_id" : "id du sheets",
            "desc" : "Description de cette feuille",
            "sheet_name" : "le nom de la feuille",
            "columns" : [
                {"name" : "nom de la colonne"},
                {"name" : "nom de la colonne", "options" : []},
            ]
        }
    }
}
```