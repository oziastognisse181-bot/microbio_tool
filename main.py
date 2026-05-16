# main.py
# Point d'entrée du programme
# Chef d'orchestre — coordonne tout
from reports.pdf_report import generer_pdf
from reports.excel_report import generer_excel
from models.analyse import Analyse
from data.normes import liste_produits, liste_microorganismes
from utils.validators import (valider_colonies, valider_volume,
                               valider_exposant, valider_produit,
                               valider_microorganisme)

def saisir_produit():
    """Demande et valide le nom du produit"""
    print("\n=== PRODUITS DISPONIBLES ===")
    for p in liste_produits():
        print(f"  - {p}")

    while True:
        produit = input("\nEntrez le nom du produit : ").strip().lower()
        valide, message = valider_produit(produit)
        if valide:
            return produit
        print(f"❌ {message}")

def saisir_int(message):
    """Saisie sécurisée d'un entier"""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("❌ Entrez un nombre entier valide.")

def saisir_float(message):
    """Saisie sécurisée d'un nombre décimal"""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("❌ Entrez un nombre valide.")

def saisir_analyses(produit):
    """Boucle de saisie des analyses"""
    liste = []

    print(f"\n=== MICROORGANISMES DISPONIBLES POUR {produit.upper()} ===")
    for m in liste_microorganismes(produit):
        print(f"  - {m}")

    while True:
        continuer = input("\nSaisir une analyse ? (oui/non) : ").strip().lower()
        if continuer == "non":
            break
        if continuer != "oui":
            print("❌ Répondez par oui ou non.")
            continue

        # Saisie microorganisme
        while True:
            micro = input("Microorganisme : ").strip().lower()
            valide, message = valider_microorganisme(produit, micro)
            if valide:
                break
            print(f"❌ {message}")

        # Saisie colonies
        while True:
            colonies = saisir_int("Nombre de colonies : ")
            valide, message = valider_colonies(colonies)
            if valide:
                break
            print(f"❌ {message}")

        # Saisie volume
        while True:
            volume = saisir_float("Volume (ex: 0.1) : ")
            valide, message = valider_volume(volume)
            if valide:
                break
            print(f"❌ {message}")

        # Saisie exposant dilution
        while True:
            exposant = saisir_int("Exposant dilution (ex: -3) : ")
            valide, message = valider_exposant(exposant)
            if valide:
                break
            print(f"❌ {message}")

        # Création et évaluation
        analyse = Analyse(produit, micro, colonies, volume, exposant)
        analyse.evaluer()
        analyse.afficher()
        liste.append(analyse)

    return liste

def decision_finale(liste):
    """Décision globale basée sur toutes les analyses"""
    for analyse in liste:
        if analyse.statut == "non_conforme":
            return "NON CONFORME ❌"
        if analyse.statut == "acceptable":
            return "ACCEPTABLE ⚠️"
    return "CONFORME ✅"

def synthese(liste, produit):
    """Affiche la synthèse complète"""
    print("\n" + "="*50)
    print("       SYNTHESE DE L'ANALYSE")
    print("="*50)
    print(f"Produit analysé : {produit}")
    print(f"Nombre d'analyses : {len(liste)}")
    print("-"*50)
    for a in liste:
        print(f"{a.microorganisme:<25} | {a.ufc_g:>12.2f} UFC/g | {a.statut}")
    print("-"*50)
    decision = decision_finale(liste)
    print(f"\nDECISION FINALE : {decision}")
    print("="*50)
    return decision

def lancer():
    """Fonction principale"""
    print("\n" + "="*50)
    print("   OUTIL D'ANALYSE MICROBIOLOGIQUE")
    print("   Afrique de l'Ouest — v1.0")
    print("="*50)

    produit = saisir_produit()
    liste = saisir_analyses(produit)

    if not liste:
        print("⚠️ Aucune analyse saisie.")
        return

    decision = synthese(liste, produit)
    generer_pdf(liste,produit,decision)
    generer_excel(liste,produit,decision)

# Point d'entrée
lancer()
