"""
Générer une adresse email pour chaque salarié.

Lit "salaries.csv" (colonnes : nom, prenom, service) et crée
"salaries_avec_emails.csv" avec une colonne "email" en plus.

Format attendu : prenom.nom@entreprise.com
  - tout en minuscules
  - sans accents          (Hélène Dubois    -> helene.dubois@entreprise.com)
  - sans espaces           (De La Fontaine   -> camille.delafontaine@entreprise.com)
  - sans apostrophes       (N'Diaye          -> awa.ndiaye@entreprise.com)
  - les tirets sont gardés (Jean-Baptiste    -> jean-baptiste.roux@entreprise.com)

Le fichier salaries.csv n'est jamais modifié : on écrit dans un nouveau fichier.
"""

from pathlib import Path
import csv
import unicodedata

folder = Path(__file__).parent
input_file = folder / "salaries.csv"
output_file = folder / "salaries_avec_emails.csv"
DOMAIN = "entreprise.com"


def clean(text):
    """Transforme un nom ou un prénom en morceau d'adresse email."""
    # TODO 1 : enlever les espaces au début et à la fin

    # TODO 2 : mettre en minuscules

    # TODO 3 : enlever les accents (voir unicodedata.normalize)

    # TODO 4 : enlever les espaces et les apostrophes restants

    return text


# TODO 5 : ouvrir salaries.csv et lire chaque ligne avec csv.DictReader

    # TODO 6 : construire l'email avec clean() sur le prénom et le nom

# TODO 7 : écrire toutes les lignes (avec la colonne email) dans
#          salaries_avec_emails.csv avec csv.DictWriter

# TODO 8 : afficher le nombre d'emails générés
