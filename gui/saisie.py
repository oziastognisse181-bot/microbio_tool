# gui/saisie.py
# Fenêtre de saisie des données d'analyse — MicroLab Analyzer

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Permet d'importer les modules backend depuis la racine du projet
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from data.normes import liste_produits, liste_microorganismes
from models.analyse import Analyse

# ─── PALETTE DE COULEURS (identique à accueil.py) ──────────────────────
COULEURS = {
    "fond":          "#0D1117",
    "surface":       "#161B22",
    "bordure":       "#21262D",
    "accent":        "#00D4AA",
    "accent_sombre": "#009E80",
    "blanc":         "#E6EDF3",
    "gris":          "#8B949E",
    "rouge":         "#FF6B6B",
    "vert":          "#00D4AA",
    "orange":        "#FFA657",
}


class FenetreSaisie(tk.Toplevel):
    """Fenêtre de saisie des données d'analyse"""

    def __init__(self, parent):
        super().__init__(parent)

        # ─── CONFIGURATION FENÊTRE ──────────────────────────────────────
        self.title("MicroLab Analyzer — Nouvelle Analyse")
        self.geometry("900x500")
        self.resizable(True, True)
        self.configure(bg=COULEURS["fond"])

        # Référence au parent (accueil)
        self.parent = parent

        # Liste des analyses ajoutées
        self.analyses = []

        # Centrer la fenêtre
        self._centrer_fenetre(820, 640)

        # Construire l'interface
        self._construire_interface()

    def _centrer_fenetre(self, largeur, hauteur):
        self.update_idletasks()
        x = (self.winfo_screenwidth()  // 2) - (largeur  // 2)
        y = (self.winfo_screenheight() // 2) - (hauteur  // 2)
        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")

    def _construire_interface(self):
        """Construit tous les éléments visuels"""

        # ── BANDE SUPÉRIEURE ────────────────────────────────────────────
        tk.Frame(self, bg=COULEURS["accent"], height=4).pack(fill="x", side="top")

        # ── EN-TÊTE ─────────────────────────────────────────────────────
        entete = tk.Frame(self, bg=COULEURS["surface"], height=60)
        entete.pack(fill="x")
        entete.pack_propagate(False)

        tk.Label(
            entete,
            text="🔬  Nouvelle Analyse",
            font=("Georgia", 16, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["blanc"],
        ).pack(side="left", padx=24, pady=12)

        tk.Label(
            entete,
            text="Remplissez les champs puis ajoutez l'analyse",
            font=("Segoe UI", 9),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(side="left", padx=8, pady=12)

        # ── ZONE PRINCIPALE (formulaire + tableau) ───────────────────────
        zone_principale = tk.Frame(self, bg=COULEURS["fond"])
        zone_principale.pack(fill="both", expand=True, padx=20, pady=16)

        # Colonne gauche — Formulaire
        self._construire_formulaire(zone_principale)

        # Colonne droite — Tableau des analyses
        self._construire_tableau(zone_principale)

        # ── BARRE DE BOUTONS EN BAS ─────────────────────────────────────
        self._construire_barre_boutons()

        # ── BARRE DE STATUT ─────────────────────────────────────────────
        barre_statut = tk.Frame(self, bg=COULEURS["surface"], height=32)
        barre_statut.pack(fill="x", side="bottom")
        barre_statut.pack_propagate(False)

        self.label_statut = tk.Label(
            barre_statut,
            text="Prêt — Sélectionnez un produit pour commencer",
            font=("Segoe UI", 8),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        )
        self.label_statut.pack(side="left", padx=16, pady=6)

        # ── BANDE INFÉRIEURE ────────────────────────────────────────────
        tk.Frame(self, bg=COULEURS["accent"], height=2).pack(fill="x", side="bottom")

    def _construire_formulaire(self, parent):
        """Construit la colonne gauche avec le formulaire de saisie"""

        cadre = tk.Frame(parent, bg=COULEURS["surface"], width=360)
        cadre.pack(side="left", fill="y", padx=(0, 12))
        cadre.pack_propagate(False)

        # Titre formulaire
        tk.Label(
            cadre,
            text="Données de l'analyse",
            font=("Segoe UI", 11, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["accent"],
        ).pack(anchor="w", padx=20, pady=(16, 12))

        # Séparateur
        tk.Frame(cadre, bg=COULEURS["bordure"], height=1).pack(fill="x", padx=20)

        # ── Champ : Produit ─────────────────────────────────────────────
        self._label(cadre, "Produit analysé")
        self.combo_produit = ttk.Combobox(
            cadre,
            values=liste_produits(),
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.combo_produit.pack(fill="x", padx=20, pady=(4, 12))
        self.combo_produit.bind("<<ComboboxSelected>>", self._on_produit_change)

        # ── Champ : Microorganisme ──────────────────────────────────────
        self._label(cadre, "Microorganisme")
        self.combo_micro = ttk.Combobox(
            cadre,
            values=[],
            state="disabled",
            font=("Segoe UI", 10),
        )
        self.combo_micro.pack(fill="x", padx=20, pady=(4, 12))

        # ── Champ : Colonies ────────────────────────────────────────────
        self._label(cadre, "Nombre de colonies comptées")
        self.entry_colonies = tk.Entry(
            cadre,
            font=("Segoe UI", 10),
            bg=COULEURS["bordure"],
            fg=COULEURS["blanc"],
            insertbackground=COULEURS["accent"],
            relief="flat",
        )
        self.entry_colonies.pack(fill="x", padx=20, ipady=6, pady=(4, 12))

        # ── Champ : Volume ──────────────────────────────────────────────
        self._label(cadre, "Volume ensemencé (mL)")
        self.entry_volume = tk.Entry(
            cadre,
            font=("Segoe UI", 10),
            bg=COULEURS["bordure"],
            fg=COULEURS["blanc"],
            insertbackground=COULEURS["accent"],
            relief="flat",
        )
        self.entry_volume.pack(fill="x", padx=20, ipady=6, pady=(4, 12))
        self.entry_volume.insert(0, "0.1")  # Valeur par défaut commune

        # ── Champ : Exposant dilution ───────────────────────────────────
        self._label(cadre, "Exposant de dilution (ex: -3 pour 10⁻³)")
        self.entry_exposant = tk.Entry(
            cadre,
            font=("Segoe UI", 10),
            bg=COULEURS["bordure"],
            fg=COULEURS["blanc"],
            insertbackground=COULEURS["accent"],
            relief="flat",
        )
        self.entry_exposant.pack(fill="x", padx=20, ipady=6, pady=(4, 12))
        self.entry_exposant.insert(0, "-3")  # Valeur par défaut commune

        # ── Bouton Ajouter ──────────────────────────────────────────────
        tk.Frame(cadre, bg=COULEURS["bordure"], height=1).pack(fill="x", padx=20, pady=8)

        btn_ajouter = tk.Button(
            cadre,
            text="  ✔  Ajouter cette analyse",
            font=("Segoe UI", 10, "bold"),
            bg=COULEURS["accent"],
            fg=COULEURS["fond"],
            activebackground=COULEURS["accent_sombre"],
            activeforeground=COULEURS["fond"],
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self._ajouter_analyse,
        )
        btn_ajouter.pack(padx=20, pady=8, fill="x")
        btn_ajouter.bind("<Enter>", lambda e: btn_ajouter.config(bg=COULEURS["accent_sombre"]))
        btn_ajouter.bind("<Leave>", lambda e: btn_ajouter.config(bg=COULEURS["accent"]))

    def _construire_tableau(self, parent):
        """Construit la colonne droite avec le tableau des analyses"""

        cadre = tk.Frame(parent, bg=COULEURS["surface"])
        cadre.pack(side="left", fill="both", expand=True)

        # Titre tableau
        tk.Label(
            cadre,
            text="Analyses ajoutées",
            font=("Segoe UI", 11, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["accent"],
        ).pack(anchor="w", padx=20, pady=(16, 12))

        tk.Frame(cadre, bg=COULEURS["bordure"], height=1).pack(fill="x", padx=20)

        # ── Tableau Treeview ────────────────────────────────────────────
        colonnes = ("produit", "microorganisme", "colonies", "volume", "exposant")

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Treeview",
            background=COULEURS["fond"],
            foreground=COULEURS["blanc"],
            fieldbackground=COULEURS["fond"],
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Custom.Treeview.Heading",
            background=COULEURS["bordure"],
            foreground=COULEURS["gris"],
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        style.map("Custom.Treeview", background=[("selected", COULEURS["accent_sombre"])])

        self.tableau = ttk.Treeview(
            cadre,
            columns=colonnes,
            show="headings",
            style="Custom.Treeview",
            height=10,
        )

        # Définir les en-têtes
        entetes = {
            "produit":        ("Produit",        120),
            "microorganisme": ("Microorganisme", 120),
            "colonies":       ("Colonies",        70),
            "volume":         ("Volume",          60),
            "exposant":       ("Exposant",        70),
        }
        for col, (titre, largeur) in entetes.items():
            self.tableau.heading(col, text=titre)
            self.tableau.column(col, width=largeur, anchor="center")

        self.tableau.pack(fill="both", expand=True, padx=20, pady=12)

        # ── Bouton supprimer ligne ──────────────────────────────────────
        btn_suppr = tk.Button(
            cadre,
            text="🗑  Supprimer la sélection",
            font=("Segoe UI", 9),
            bg=COULEURS["fond"],
            fg=COULEURS["rouge"],
            activebackground=COULEURS["surface"],
            activeforeground=COULEURS["rouge"],
            relief="flat",
            cursor="hand2",
            command=self._supprimer_selection,
        )
        btn_suppr.pack(anchor="e", padx=20, pady=(0, 8))

    def _construire_barre_boutons(self):
        """Barre de boutons en bas de la fenêtre"""

        barre = tk.Frame(self, bg=COULEURS["surface"], height=56)
        barre.pack(fill="x", side="bottom")
        barre.pack_propagate(False)

        # Bouton Retour
        btn_retour = tk.Button(
            barre,
            text="← Retour",
            font=("Segoe UI", 10),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
            activebackground=COULEURS["bordure"],
            activeforeground=COULEURS["blanc"],
            relief="flat",
            cursor="hand2",
            command=self.destroy,
        )
        btn_retour.pack(side="left", padx=20, pady=10)

        # Bouton Calculer (principal)
        self.btn_calculer = tk.Button(
            barre,
            text="  ▶  Calculer & Générer Rapports",
            font=("Segoe UI", 11, "bold"),
            bg=COULEURS["accent"],
            fg=COULEURS["fond"],
            activebackground=COULEURS["accent_sombre"],
            activeforeground=COULEURS["fond"],
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8,
            command=self._lancer_calcul,
        )
        self.btn_calculer.pack(side="right", padx=20, pady=8)
        self.btn_calculer.bind("<Enter>", lambda e: self.btn_calculer.config(bg=COULEURS["accent_sombre"]))
        self.btn_calculer.bind("<Leave>", lambda e: self.btn_calculer.config(bg=COULEURS["accent"]))

    # ─── MÉTHODES LOGIQUES ─────────────────────────────────────────────

    def _label(self, parent, texte):
        """Crée un label de formulaire standard"""
        tk.Label(
            parent,
            text=texte,
            font=("Segoe UI", 9),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(anchor="w", padx=20)

    def _on_produit_change(self, event):
        """Met à jour la liste des microorganismes quand le produit change"""
        produit = self.combo_produit.get()
        micros = liste_microorganismes(produit)
        self.combo_micro.config(values=micros, state="readonly")
        self.combo_micro.set("")
        self._maj_statut(f"Produit sélectionné : {produit} — {len(micros)} microorganisme(s) disponible(s)")

    def _ajouter_analyse(self):
        """Valide et ajoute une analyse à la liste"""

        produit       = self.combo_produit.get()
        microorganisme = self.combo_micro.get()
        colonies_str  = self.entry_colonies.get().strip()
        volume_str    = self.entry_volume.get().strip()
        exposant_str  = self.entry_exposant.get().strip()

        # ── Vérifications ───────────────────────────────────────────────
        if not produit:
            messagebox.showwarning("Champ manquant", "Veuillez sélectionner un produit.")
            return
        if not microorganisme:
            messagebox.showwarning("Champ manquant", "Veuillez sélectionner un microorganisme.")
            return
        if not colonies_str:
            messagebox.showwarning("Champ manquant", "Veuillez entrer le nombre de colonies.")
            return
        if not volume_str:
            messagebox.showwarning("Champ manquant", "Veuillez entrer le volume.")
            return
        if not exposant_str:
            messagebox.showwarning("Champ manquant", "Veuillez entrer l'exposant de dilution.")
            return

        # ── Conversion des types ────────────────────────────────────────
        try:
            colonies = int(colonies_str)
        except ValueError:
            messagebox.showerror("Erreur", "Le nombre de colonies doit être un entier (ex: 240).")
            return

        try:
            volume = float(volume_str)
        except ValueError:
            messagebox.showerror("Erreur", "Le volume doit être un nombre (ex: 0.1).")
            return

        try:
            exposant = int(exposant_str)
        except ValueError:
            messagebox.showerror("Erreur", "L'exposant doit être un entier (ex: -3).")
            return

        # ── Créer l'objet Analyse et stocker ────────────────────────────
        analyse = Analyse(produit, microorganisme, colonies, volume, exposant)
        self.analyses.append(analyse)

        # ── Ajouter au tableau ──────────────────────────────────────────
        self.tableau.insert(
            "", "end",
            values=(produit, microorganisme, colonies, volume, exposant)
        )

        # ── Réinitialiser le champ colonies ─────────────────────────────
        self.entry_colonies.delete(0, tk.END)

        self._maj_statut(f"✔ Analyse ajoutée — {len(self.analyses)} analyse(s) au total")

    def _supprimer_selection(self):
        """Supprime la ligne sélectionnée dans le tableau"""
        selection = self.tableau.selection()
        if not selection:
            messagebox.showinfo("Info", "Sélectionnez une ligne à supprimer.")
            return
        index = self.tableau.index(selection[0])
        self.tableau.delete(selection[0])
        self.analyses.pop(index)
        self._maj_statut(f"Ligne supprimée — {len(self.analyses)} analyse(s) restante(s)")

    def _lancer_calcul(self):
        """Lance le calcul et ouvre la fenêtre de résultats"""
        if not self.analyses:
            messagebox.showwarning("Aucune analyse", "Ajoutez au moins une analyse avant de calculer.")
            return

        # Évaluer chaque analyse
        for analyse in self.analyses:
            analyse.evaluer()

        # Ouvrir la fenêtre de résultats (sera codée ensuite)
        from gui.resultats import FenetreResultats
        FenetreResultats(self, self.analyses)

    def _maj_statut(self, message):
        """Met à jour le message de la barre de statut"""
        self.label_statut.config(text=message)


# ─── LANCEMENT DIRECT (test) ───────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Cache la fenêtre root pendant le test
    app = FenetreSaisie(root)
    root.mainloop()
