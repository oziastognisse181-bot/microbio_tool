# reports/excel_report.py
# Export Excel avec historique cumulatif
# Bibliothèque : openpyxl

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime
import os

FICHIER_HISTORIQUE = "output/historique_analyses.xlsx"


def _decision_produit(analyses):
    """Calcule la décision pour un groupe d'analyses du même produit"""
    for a in analyses:
        if a.statut == "non_conforme":
            return "NON CONFORME"
    return "CONFORME"


def generer_excel(liste, produit, decision):
    """Génère ou met à jour le fichier Excel historique"""

    os.makedirs("output", exist_ok=True)

    # Charger existant ou créer nouveau
    if os.path.exists(FICHIER_HISTORIQUE):
        classeur = load_workbook(FICHIER_HISTORIQUE)
        feuille = classeur.active
    else:
        classeur = Workbook()
        feuille = classeur.active
        feuille.title = "Historique Analyses"
        _creer_entete(feuille)

    # Couleurs statuts
    couleurs_statut = {
        "conforme":     "00CC00",
        "acceptable":   "FF8800",
        "non_conforme": "CC0000",
    }

    # Couleurs décision
    couleurs_decision = {
        "CONFORME":     "00CC00",
        "NON CONFORME": "CC0000",
    }

    # Grouper les analyses par produit — même logique que le PDF
    groupes = {}
    for a in liste:
        if a.produit not in groupes:
            groupes[a.produit] = []
        groupes[a.produit].append(a)

    # Ajouter les lignes — une ligne par analyse, décision calculée par produit
    date_str = datetime.now().strftime("%d/%m/%Y %H:%M")

    for nom_produit, analyses in groupes.items():

        # Décision calculée localement pour ce produit
        decision_produit = _decision_produit(analyses)

        for a in analyses:
            ligne = [
                date_str,
                nom_produit,
                a.microorganisme,
                round(a.ufc_g, 2),
                a.unite,
                a.statut.upper(),
                decision_produit,
                a.source,
            ]
            feuille.append(ligne)

            derniere_ligne = feuille.max_row

            # Colorier colonne Statut (colonne 6)
            cellule_statut = feuille.cell(row=derniere_ligne, column=6)
            couleur_s = couleurs_statut.get(a.statut, "FFFFFF")
            cellule_statut.fill = PatternFill(fill_type="solid", fgColor=couleur_s)
            cellule_statut.font = Font(bold=True, color="FFFFFF")
            cellule_statut.alignment = Alignment(horizontal="center")

            # Colorier colonne Décision (colonne 7)
            cellule_decision = feuille.cell(row=derniere_ligne, column=7)
            couleur_d = couleurs_decision.get(decision_produit, "FFFFFF")
            cellule_decision.fill = PatternFill(fill_type="solid", fgColor=couleur_d)
            cellule_decision.font = Font(bold=True, color="FFFFFF")
            cellule_decision.alignment = Alignment(horizontal="center")

    classeur.save(FICHIER_HISTORIQUE)
    print(f"Historique Excel mis a jour : {FICHIER_HISTORIQUE}")
    return FICHIER_HISTORIQUE


def _creer_entete(feuille):
    """Crée la ligne d'en-tête du fichier Excel"""

    entetes = [
        "Date",
        "Produit",
        "Microorganisme",
        "UFC/g",
        "Unite",
        "Statut",
        "Decision",
        "Source normative",
    ]

    # Largeurs colonnes
    largeurs = [18, 20, 25, 12, 12, 15, 16, 35]
    colonnes = ["A", "B", "C", "D", "E", "F", "G", "H"]
    for col, largeur in zip(colonnes, largeurs):
        feuille.column_dimensions[col].width = largeur

    # Écriture et style en-tête
    for i, entete in enumerate(entetes, start=1):
        cellule = feuille.cell(row=1, column=i, value=entete)
        cellule.font = Font(bold=True, color="FFFFFF")
        cellule.fill = PatternFill(fill_type="solid", fgColor="003366")
        cellule.alignment = Alignment(horizontal="center")
