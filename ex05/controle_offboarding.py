"""
Contrôle d'offboarding : trouver les comptes encore actifs pour des
personnes qui ne font plus partie de l'entreprise.

  - rh_salaries.csv    : la liste officielle des salariés (source RH)
  - comptes_actifs.csv : les comptes actifs dans l'outil (ex. Google Workspace)

Un compte "orphelin" = un email présent dans comptes_actifs.csv
mais absent de rh_salaries.csv.

Attention : les deux fichiers ne sont pas parfaitement propres
(majuscules, espaces...). Deux emails qui désignent la même personne
doivent être reconnus comme identiques.
"""

from pathlib import Path
import csv

folder = Path(__file__).parent
hr_file = folder / "rh_salaries.csv"
accounts_file = folder / "comptes_actifs.csv"

# Comptes techniques : ils ne correspondent à personne, c'est normal
# qu'ils ne soient pas dans la liste RH. Ils ne doivent pas être signalés.
SERVICE_ACCOUNTS = {"it-admin@entreprise.com", "noreply@entreprise.com"}


def normalize(email):
    """Met un email sous une forme comparable."""
    # TODO 1 : enlever les espaces autour et mettre en minuscules
    return email


# TODO 2 : lire rh_salaries.csv et ranger les emails (normalisés)
#          dans un ensemble (set) hr_emails

# TODO 3 : faire de même avec comptes_actifs.csv -> account_emails

# TODO 4 : calculer les comptes orphelins avec une différence d'ensembles,
#          sans oublier d'écarter les comptes techniques

# TODO 5 : afficher les comptes orphelins, triés par ordre alphabétique,
#          puis leur nombre
