"""
Rapport d'inventaire du parc informatique.

Lit "inventaire_parc.xlsx" (feuille "Parc") dont les colonnes sont :
  numero_serie | modele | date_achat | utilisateur | statut

Le rapport doit afficher :
  1. les machines de plus de 4 ans (à renouveler), avec leur âge
     et leur utilisateur (ou "en stock" s'il n'y en a pas)
  2. le nombre de machines par modèle

Prérequis : la librairie openpyxl, à installer une fois dans le
terminal de PyCharm (avec le .venv du projet actif) :
    pip install openpyxl
"""

from pathlib import Path
from datetime import date
from openpyxl import load_workbook

folder = Path(__file__).parent
inventory_file = folder / "inventaire_parc.xlsx"
MAX_AGE_YEARS = 4

workbook = load_workbook(inventory_file)
sheet = workbook["Parc"]

today = date.today()
old_machines = []   # les machines à renouveler
models = {}         # nombre de machines par modèle, ex. {"MacBook Air 13": 6}

# TODO 1 : parcourir les lignes de la feuille, sans la ligne d'en-tête
#          (indice : sheet.iter_rows(min_row=2, values_only=True))

    # TODO 2 : récupérer les 5 valeurs de la ligne dans 5 variables

    # TODO 3 : compter le modèle dans le dictionnaire `models`
    #          (attention : certains modèles sont mal saisis)

    # TODO 4 : si la date d'achat est connue, calculer l'âge en années
    #          et ajouter la machine à old_machines si elle a plus de 4 ans

# TODO 5 : afficher les machines à renouveler, de la plus ancienne
#          à la plus récente

# TODO 6 : afficher le nombre de machines par modèle
