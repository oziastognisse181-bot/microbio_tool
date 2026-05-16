# gui/resultats.py
# Fenêtre des résultats — MicroLab Analyzer

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from reports.pdf_report import generer_pdf
from reports.excel_report import generer_excel

# ─── PALETTE DE COULEURS ───────────────────────────────────────────────
COULEURS = {
    "fond":          "#0D1117",
    "surface":       "#161B22",
    "bordure":       "#21262D",
    "accent":        "#00D4AA",
    "accent_sombre": "#009E80",
    "blanc":         "#E6EDF3",
    "gris":          "#8B949E",
    "rouge":         "#FF6B6B",
    "orange":        "#FFA657",
    "vert":          "#3FB950",
}

# ─── COULEURS PAR STATUT ───────────────────────────────────────────────
STATUT_COULEURS = {
    "conforme":              COULEURS["vert"],
    "acceptable":            COULEURS["orange"],
    "non_conforme":          COULEURS["rouge"],
    "produit_inconnu":       COULEURS["gris"],
    "microorganisme_inconnu":COULEURS["gris"],
}

STATUT_TEXTES = {
    "conforme":              "CONFORME",
    "acceptable":            "ACCEPTABLE",
    "non_conforme":          "NON CONFORME",
    "produit_inconnu":       "PRODUIT INCONNU",
    "microorganisme_inconnu":"MICROORGANISME INCONNU",
}


class FenetreResultats(tk.Toplevel):
    """Fenêtre d'affichage des résultats d'analyse"""

    def __init__(self, parent, analyses):
        super().__init__(parent)

        self.analyses = analyses
        self.decision = self._calculer_decision()

        # ─── CONFIGURATION FENÊTRE ──────────────────────────────────────
        self.title("MicroLab Analyzer — Résultats")
        self.geometry("860x580")
        self.resizable(False, False)
        self.configure(bg=COULEURS["fond"])
        self._centrer_fenetre(860, 580)

        # ─── CONSTRUCTION ───────────────────────────────────────────────
        self._construire_interface()

    def _centrer_fenetre(self, largeur, hauteur):
        self.update_idletasks()
        x = (self.winfo_screenwidth()  // 2) - (largeur  // 2)
        y = (self.winfo_screenheight() // 2) - (hauteur  // 2)
        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")

    def _calculer_decision(self):
        """Détermine la décision globale selon les statuts"""
        statuts = [a.statut for a in self.analyses]
        if "non_conforme" in statuts:
            return "NON CONFORME"
        elif "acceptable" in statuts:
            return "ACCEPTABLE"
        else:
            return "CONFORME"

    def _construire_interface(self):

        # ── BANDE SUPÉRIEURE ────────────────────────────────────────────
        tk.Frame(self, bg=COULEURS["accent"], height=4).pack(fill="x", side="top")

        # ── EN-TÊTE ─────────────────────────────────────────────────────
        entete = tk.Frame(self, bg=COULEURS["surface"], height=60)
        entete.pack(fill="x")
        entete.pack_propagate(False)

        tk.Label(
            entete,
            text="  Résultats de l'Analyse",
            font=("Georgia", 16, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["blanc"],
        ).pack(side="left", padx=24, pady=12)

        produit = self.analyses[0].produit if self.analyses else ""
        tk.Label(
            entete,
            text=f"Produit : {produit}  •  {len(self.analyses)} analyse(s)",
            font=("Segoe UI", 9),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(side="left", padx=8, pady=12)

        # ── ZONE DÉCISION FINALE ────────────────────────────────────────
        self._construire_zone_decision()

        # ── TABLEAU DES RÉSULTATS ───────────────────────────────────────
        self._construire_tableau_resultats()

        # ── BARRE DE BOUTONS ────────────────────────────────────────────
        self._construire_barre_boutons()

        # ── BARRE DE STATUT ─────────────────────────────────────────────
        barre_statut = tk.Frame(self, bg=COULEURS["surface"], height=32)
        barre_statut.pack(fill="x", side="bottom")
        barre_statut.pack_propagate(False)

        self.label_statut = tk.Label(
            barre_statut,
            text="Analyse terminée — Générez vos rapports PDF ou Excel",
            font=("Segoe UI", 8),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        )
        self.label_statut.pack(side="left", padx=16, pady=6)

        # ── BANDE INFÉRIEURE ────────────────────────────────────────────
        tk.Frame(self, bg=COULEURS["accent"], height=2).pack(fill="x", side="bottom")

    def _construire_zone_decision(self):
        """Zone centrale avec la décision finale en grand"""

        # Couleur selon décision
        if self.decision == "NON CONFORME":
            couleur = COULEURS["rouge"]
            icone  = "[X]"
        elif self.decision == "ACCEPTABLE":
            couleur = COULEURS["orange"]
            icone  = "[!]"
        else:
            couleur = COULEURS["vert"]
            icone  = "[OK]"

        zone = tk.Frame(self, bg=COULEURS["fond"], height=90)
        zone.pack(fill="x", padx=24, pady=(16, 8))
        zone.pack_propagate(False)

        # Cadre coloré avec bordure gauche
        cadre_decision = tk.Frame(zone, bg=COULEURS["surface"])
        cadre_decision.pack(fill="both", expand=True)

        # Barre de couleur à gauche
        tk.Frame(cadre_decision, bg=couleur, width=6).pack(side="left", fill="y")

        # Contenu décision
        contenu = tk.Frame(cadre_decision, bg=COULEURS["surface"])
        contenu.pack(side="left", fill="both", expand=True, padx=20, pady=12)

        tk.Label(
            contenu,
            text="DÉCISION FINALE",
            font=("Segoe UI", 8, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(anchor="w")

        tk.Label(
            contenu,
            text=f"{icone}  {self.decision}",
            font=("Georgia", 20, "bold"),
            bg=COULEURS["surface"],
            fg=couleur,
        ).pack(anchor="w")

    def _construire_tableau_resultats(self):
        """Tableau détaillé de tous les résultats"""

        cadre = tk.Frame(self, bg=COULEURS["surface"])
        cadre.pack(fill="both", expand=True, padx=24, pady=(0, 12))

        tk.Label(
            cadre,
            text="Détail des résultats",
            font=("Segoe UI", 10, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["accent"],
        ).pack(anchor="w", padx=16, pady=(12, 8))

        tk.Frame(cadre, bg=COULEURS["bordure"], height=1).pack(fill="x", padx=16)

        # ── Style Treeview ───────────────────────────────────────────────
        colonnes = ("microorganisme", "colonies", "volume", "exposant", "ufc_g", "statut")

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Res.Treeview",
            background=COULEURS["fond"],
            foreground=COULEURS["blanc"],
            fieldbackground=COULEURS["fond"],
            rowheight=30,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Res.Treeview.Heading",
            background=COULEURS["bordure"],
            foreground=COULEURS["gris"],
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        style.map("Res.Treeview", background=[("selected", COULEURS["accent_sombre"])])

        self.tableau = ttk.Treeview(
            cadre,
            columns=colonnes,
            show="headings",
            style="Res.Treeview",
            height=7,
        )

        entetes = {
            "microorganisme": ("Microorganisme", 180),
            "colonies":       ("Colonies",        80),
            "volume":         ("Volume (mL)",     90),
            "exposant":       ("Dilution",         80),
            "ufc_g":          ("UFC/g",           120),
            "statut":         ("Statut",          120),
        }
        for col, (titre, largeur) in entetes.items():
            self.tableau.heading(col, text=titre)
            self.tableau.column(col, width=largeur, anchor="center")

        # Remplir le tableau
        for a in self.analyses:
            statut_texte = STATUT_TEXTES.get(a.statut, a.statut.upper())
            ufc_formate  = f"{a.ufc_g:.2e}"  # Notation scientifique

            self.tableau.insert(
                "", "end",
                values=(
                    a.microorganisme,
                    a.colonies,
                    a.volume,
                    f"10^{a.exposant_dilution}",
                    ufc_formate,
                    statut_texte,
                ),
                tags=(a.statut,)
            )

        # Couleurs par tag
        self.tableau.tag_configure("conforme",     foreground=COULEURS["vert"])
        self.tableau.tag_configure("acceptable",   foreground=COULEURS["orange"])
        self.tableau.tag_configure("non_conforme", foreground=COULEURS["rouge"])

        self.tableau.pack(fill="both", expand=True, padx=16, pady=12)

    def _construire_barre_boutons(self):
        """Barre de boutons pour PDF, Excel et retour"""

        barre = tk.Frame(self, bg=COULEURS["surface"], height=56)
        barre.pack(fill="x", side="bottom")
        barre.pack_propagate(False)

        # Bouton Retour
        btn_retour = tk.Button(
            barre,
            text="← Nouvelle Analyse",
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

        # Bouton Excel
        btn_excel = tk.Button(
            barre,
            text="    Exporter Excel",
            font=("Segoe UI", 10, "bold"),
            bg=COULEURS["surface"],
            fg=COULEURS["accent"],
            activebackground=COULEURS["bordure"],
            activeforeground=COULEURS["accent"],
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self._generer_excel,
        )
        btn_excel.pack(side="right", padx=8, pady=8)

        # Bouton PDF
        btn_pdf = tk.Button(
            barre,
            text="    Générer PDF",
            font=("Segoe UI", 10, "bold"),
            bg=COULEURS["accent"],
            fg=COULEURS["fond"],
            activebackground=COULEURS["accent_sombre"],
            activeforeground=COULEURS["fond"],
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self._generer_pdf,
        )
        btn_pdf.pack(side="right", padx=4, pady=8)
        btn_pdf.bind("<Enter>", lambda e: btn_pdf.config(bg=COULEURS["accent_sombre"]))
        btn_pdf.bind("<Leave>", lambda e: btn_pdf.config(bg=COULEURS["accent"]))

    # ─── MÉTHODES RAPPORTS ─────────────────────────────────────────────

    def _generer_pdf(self):
        """Génère le rapport PDF"""
        try:
            produit = self.analyses[0].produit
            fichier = generer_pdf(self.analyses, produit, self.decision)
            self.label_statut.config(
                text=f" PDF généré : {fichier}",
                fg=COULEURS["vert"]
            )
            messagebox.showinfo(
                "PDF généré",
                f"Rapport PDF créé avec succès !\n\n{fichier}"
            )
        except Exception as e:
            messagebox.showerror("Erreur PDF", f"Erreur lors de la génération :\n{e}")

    def _generer_excel(self):
        """Génère/met à jour le fichier Excel"""
        try:
            produit = self.analyses[0].produit
            fichier = generer_excel(self.analyses, produit, self.decision)
            self.label_statut.config(
                text=f" Excel mis à jour : {fichier}",
                fg=COULEURS["vert"]
            )
            messagebox.showinfo(
                "Excel mis à jour",
                f"Historique Excel mis à jour !\n\n{fichier}"
            )
        except Exception as e:
            messagebox.showerror("Erreur Excel", f"Erreur lors de l'export :\n{e}")
