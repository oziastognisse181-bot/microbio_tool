# utils/validators.py
# Validation des entrées utilisateur

from data.normes import get_normes, liste_produits, liste_microorganismes

def valider_colonies(valeur):
    """Vérifie que le nombre de colonies est un entier positif"""
    if not isinstance(valeur, int):
        return False, "Les colonies doivent être un nombre entier."
    if valeur < 0:
        return False, "Les colonies ne peuvent pas être négatives."
    return True, "OK"

def valider_volume(valeur):
    """Vérifie que le volume est un nombre positif"""
    if not isinstance(valeur, (int, float)):
        return False, "Le volume doit être un nombre."
    if valeur <= 0:
        return False, "Le volume doit être supérieur à zéro."
    return True, "OK"

def valider_exposant(valeur):
    """Vérifie que l'exposant de dilution est un entier"""
    if not isinstance(valeur, int):
        return False, "L'exposant de dilution doit être un entier."
    return True, "OK"

def valider_produit(produit):
    """Vérifie que le produit existe dans la base de données"""
    if produit not in liste_produits():
        produits_dispo = "\n".join(liste_produits())
        return False, f"Produit inconnu. Produits disponibles :\n{produits_dispo}"
    return True, "OK"

def valider_microorganisme(produit, microorganisme):
    """Vérifie que le microorganisme existe pour ce produit"""
    if microorganisme not in liste_microorganismes(produit):
        micros_dispo = "\n".join(liste_microorganismes(produit))
        return False, f"Microorganisme inconnu pour ce produit. Disponibles :\n{micros_dispo}"
    return True, "OK"