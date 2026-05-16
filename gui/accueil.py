# gui/accueil.py
# Fenêtre d'accueil — MicroLab Analyzer
# Première fenêtre visible au lancement du logiciel

import tkinter as tk
from tkinter import font as tkfont


# ─── PALETTE DE COULEURS ───────────────────────────────────────────────
COULEURS = {
    "fond":          "#0D1117",   # Noir profond
    "surface":       "#161B22",   # Gris très sombre
    "bordure":       "#21262D",   # Gris bordure
    "accent":        "#00D4AA",   # Vert cyan — couleur principale
    "accent_sombre": "#009E80",   # Vert cyan foncé (hover)
    "blanc":         "#E6EDF3",   # Blanc doux
    "gris":          "#8B949E",   # Gris texte secondaire
    "rouge":         "#FF6B6B",   # Rouge (non conforme)
    "vert":          "#00D4AA",   # Vert (conforme)
}


class FenetreAccueil(tk.Tk):
    """Fenêtre principale d'accueil du logiciel"""

    def __init__(self):
        super().__init__()

        # ─── CONFIGURATION FENÊTRE ──────────────────────────────────────
        self.title("MicroLab Analyzer")
        self.geometry("750x520")
        self.resizable(True, True)
        self.configure(bg=COULEURS["fond"])

        # Centrer la fenêtre à l'écran
        self._centrer_fenetre(750, 520)

        # ─── CONSTRUCTION DE L'INTERFACE ────────────────────────────────
        self._construire_interface()

    def _centrer_fenetre(self, largeur, hauteur):
        """Centre la fenêtre au milieu de l'écran"""
        self.update_idletasks()
        x = (self.winfo_screenwidth()  // 2) - (largeur  // 2)
        y = (self.winfo_screenheight() // 2) - (hauteur  // 2)
        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")

    def _construire_interface(self):
        """Construit tous les éléments visuels"""

        # ── BANDE SUPÉRIEURE (accent coloré) ────────────────────────────
        bande_haut = tk.Frame(self, bg=COULEURS["accent"], height=4)
        bande_haut.pack(fill="x", side="top")

        # ── ZONE CENTRALE ───────────────────────────────────────────────
        zone_centrale = tk.Frame(self, bg=COULEURS["fond"])
        zone_centrale.pack(expand=True, fill="both", padx=60, pady=40)

        # ── LOGO TEXTE ──────────────────────────────────────────────────
        tk.Label(
            zone_centrale,
            text="🔬",
            font=("Segoe UI Emoji", 52),
            bg=COULEURS["fond"],
            fg=COULEURS["accent"],
        ).pack(pady=(0, 8))

        # ── TITRE PRINCIPAL ─────────────────────────────────────────────
        tk.Label(
            zone_centrale,
            text="MicroLab Analyzer",
            font=("Georgia", 28, "bold"),
            bg=COULEURS["fond"],
            fg=COULEURS["blanc"],
        ).pack()

        # ── SOUS-TITRE ──────────────────────────────────────────────────
        tk.Label(
            zone_centrale,
            text="Outil d'Analyse Microbiologique Professionnel",
            font=("Segoe UI", 11),
            bg=COULEURS["fond"],
            fg=COULEURS["gris"],
        ).pack(pady=(4, 0))

        # ── LIGNE DE SÉPARATION ─────────────────────────────────────────
        separateur = tk.Frame(zone_centrale, bg=COULEURS["bordure"], height=1)
        separateur.pack(fill="x", pady=28)

        # ── DESCRIPTION ─────────────────────────────────────────────────
        tk.Label(
            zone_centrale,
            text=(
                "Calculez automatiquement les UFC/g, interprétez vos résultats\n"
                "selon les normes CE n°2073/2005 et générez vos rapports PDF & Excel\n"
                "en quelques secondes."
            ),
            font=("Segoe UI", 10),
            bg=COULEURS["fond"],
            fg=COULEURS["gris"],
            justify="center",
        ).pack(pady=(0, 32))

        # ── BOUTON PRINCIPALE ───────────────────────────────────────────
        self.btn_nouvelle = tk.Button(
            zone_centrale,
            text="  ➕  Nouvelle Analyse",
            font=("Segoe UI", 12, "bold"),
            bg=COULEURS["accent"],
            fg=COULEURS["fond"],
            activebackground=COULEURS["accent_sombre"],
            activeforeground=COULEURS["fond"],
            relief="flat",
            cursor="hand2",
            padx=28,
            pady=12,
            command=self._ouvrir_saisie,
        )
        self.btn_nouvelle.pack(pady=(0, 12))

        # Effet hover sur le bouton
        self.btn_nouvelle.bind("<Enter>", lambda e: self.btn_nouvelle.config(bg=COULEURS["accent_sombre"]))
        self.btn_nouvelle.bind("<Leave>", lambda e: self.btn_nouvelle.config(bg=COULEURS["accent"]))

        # ── BOUTON QUITTER ──────────────────────────────────────────────
        btn_quitter = tk.Button(
            zone_centrale,
            text="Quitter",
            font=("Segoe UI", 9),
            bg=COULEURS["fond"],
            fg=COULEURS["gris"],
            activebackground=COULEURS["surface"],
            activeforeground=COULEURS["blanc"],
            relief="flat",
            cursor="hand2",
            command=self.destroy,
        )
        btn_quitter.pack()

        # ── BARRE DE STATUT EN BAS ──────────────────────────────────────
        barre_statut = tk.Frame(self, bg=COULEURS["surface"], height=36)
        barre_statut.pack(fill="x", side="bottom")
        barre_statut.pack_propagate(False)

        tk.Label(
            barre_statut,
            text="v1.0  •  Afrique de l'Ouest  •  Normes CE n°2073/2005",
            font=("Segoe UI", 8),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(side="left", padx=16, pady=8)

        tk.Label(
            barre_statut,
            text="EPAC — UAC  •  Bénin",
            font=("Segoe UI", 8),
            bg=COULEURS["surface"],
            fg=COULEURS["gris"],
        ).pack(side="right", padx=16, pady=8)

        # ── BANDE INFÉRIEURE ────────────────────────────────────────────
        bande_bas = tk.Frame(self, bg=COULEURS["accent"], height=2)
        bande_bas.pack(fill="x", side="bottom")

    def _ouvrir_saisie(self):
        from gui.saisie import FenetreSaisie
        FenetreSaisie(self)


# ─── LANCEMENT DIRECT (test) ───────────────────────────────────────────
if __name__ == "__main__":
    app = FenetreAccueil()
    app.mainloop()
