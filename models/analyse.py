# models/analyse.py
# Classe Analyse — cerveau du projet
# Calcul UFC/g + évaluation selon plan 3 classes (n, m, M, c)

from data.normes import get_normes, get_source, get_unite

class Analyse:

    def __init__(self, produit, microorganisme, colonies, volume, exposant_dilution):
        self.produit             = produit
        self.microorganisme      = microorganisme
        self.colonies            = colonies
        self.volume              = volume
        self.exposant_dilution   = exposant_dilution
        self.ufc_g               = self.calculer_ufc()
        self.source              = get_source(self.produit)
        self.unite               = get_unite(self.produit)
        self.statut              = None

    def calculer_ufc(self):
        """Calcule automatiquement les UFC/g"""
        return self.colonies / (self.volume * (10 ** self.exposant_dilution))

    def evaluer(self):
        """Compare UFC/g aux normes et retourne le statut"""
        normes_produit = get_normes(self.produit)

        if normes_produit is None:
            self.statut = "produit_inconnu"
            return self.statut

        if self.microorganisme not in normes_produit:
            self.statut = "microorganisme_inconnu"
            return self.statut

        norme = normes_produit[self.microorganisme]
        m = norme["m"]
        M = norme["M"]

        if self.ufc_g <= m:
            self.statut = "conforme"
        elif self.ufc_g <= M:
            self.statut = "acceptable"
        else:
            self.statut = "non_conforme"

        return self.statut

    def afficher(self):
        """Affiche le résultat d'une analyse"""
        print(f"Produit        : {self.produit}")
        print(f"Microorganisme : {self.microorganisme}")
        print(f"UFC/g          : {self.ufc_g:.2f}")
        print(f"Statut         : {self.statut}")
        print(f"Source         : {self.source}")
        print(f"Unite          : {self.unite}")
        print("-" * 40)
