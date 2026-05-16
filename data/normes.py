# data/normes.py
# Base de données des normes microbiologiques
# Projet : microbio_tool — EPAC / Université d'Abomey-Calavi, Bénin
# Plan à 3 classes : n, m, M, c
#
# SOURCES UTILISÉES :
# [A] CE 2073/2005     — Règlement européen, référence internationale gratuite
# [B] Codex CXS 243-2003 — Laits fermentés
# [C] Codex CXS 154-1985 — Farine complète de maïs
# [D] Codex Alimentarius / OMS — Eau de boisson
# [E] Estimation V1   — Aucune norme officielle harmonisée pour ce produit
#                        En attente de validation par expert microbiologiste

NORMES = {

    # =======================
    # PRODUITS LAITIERS
    # =======================

    "lait_pasteurise": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 50000,   "M": 300000,   "c": 2},
        "coliformes":            {"n": 5, "m": 10,      "M": 100,      "c": 2},
        "salmonelle":            {"n": 5, "m": 0,       "M": 0,        "c": 0},
        "listeria":              {"n": 5, "m": 0,       "M": 100,      "c": 0},
    },

    "lait_cru": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 500000,  "M": 5000000,  "c": 2},
        "coliformes":            {"n": 5, "m": 100,     "M": 1000,     "c": 2},
        "staphylocoque_aureus":  {"n": 5, "m": 100,     "M": 1000,     "c": 2},
        "salmonelle":            {"n": 5, "m": 0,       "M": 0,        "c": 0},
    },

    "lait_en_poudre": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 10000,   "M": 100000,   "c": 2},
        "staphylocoque_aureus":  {"n": 5, "m": 10,      "M": 100,      "c": 2},
        "salmonelle":            {"n": 5, "m": 0,       "M": 0,        "c": 0},
    },

    "yaourt_local": {
        "source": "Codex CXS 243-2003",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 10000,   "M": 100000,   "c": 2},
        "coliformes":            {"n": 5, "m": 10,      "M": 100,      "c": 2},
        "levures_moisissures":   {"n": 5, "m": 10,      "M": 100,      "c": 2},
    },

    # =======================
    # VIANDES
    # =======================

    "viande_fraiche": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 5000000,  "M": 50000000, "c": 2},
        "coliformes":            {"n": 5, "m": 1000,     "M": 10000,    "c": 2},
        "staphylocoque_aureus":  {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "salmonelle":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
    },

    "viande_grillee": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "bacillus_cereus":       {"n": 5, "m": 1000,     "M": 10000,    "c": 2},
    },

    "volaille": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 5000000,  "M": 50000000, "c": 2},
        "salmonelle":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
        "campylobacter":         {"n": 5, "m": 0,        "M": 0,        "c": 0},
    },

    # =======================
    # POISSONS
    # =======================

    "poisson_frais": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 1000000,  "M": 10000000, "c": 2},
        "coliformes":            {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "staphylocoque_aureus":  {"n": 5, "m": 100,      "M": 1000,     "c": 2},
    },

    "poisson_fume": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "levures_moisissures":   {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "salmonelle":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
    },

    # =======================
    # CÉRÉALES ET DÉRIVÉS
    # =======================

    "farine_mais": {
        "source": "Codex CXS 154-1985",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "levures_moisissures":   {"n": 5, "m": 1000,     "M": 10000,    "c": 2},
        "bacillus_cereus":       {"n": 5, "m": 1000,     "M": 10000,    "c": 2},
    },

    "attieke": {
        "source": "Estimation V1 - Aucune norme officielle harmonisee",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "coliformes":            {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "levures_moisissures":   {"n": 5, "m": 100,      "M": 1000,     "c": 2},
    },

    "bouillie_infantile": {
        "source": "CE 2073/2005",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 10000,    "M": 100000,   "c": 2},
        "bacillus_cereus":       {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "salmonelle":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
        "enterobacteries":       {"n": 5, "m": 0,        "M": 0,        "c": 0},
    },

    # =======================
    # BOISSONS
    # =======================

    "eau_boisson": {
        "source": "Codex Alimentarius / OMS",
        "unite": "UFC/100mL",
        "coliformes":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
        "e_coli":                {"n": 5, "m": 0,        "M": 0,        "c": 0},
        "flore_totale":          {"n": 5, "m": 100,      "M": 100,      "c": 0},
    },

    "eau_sachet": {
        "source": "Codex Alimentarius / OMS",
        "unite": "UFC/100mL",
        "coliformes":            {"n": 5, "m": 0,        "M": 0,        "c": 0},
        "e_coli":                {"n": 5, "m": 0,        "M": 0,        "c": 0},
    },

    "jus_fruit_local": {
        "source": "Estimation V1 - Aucune norme officielle harmonisee",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "levures_moisissures":   {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "coliformes":            {"n": 5, "m": 10,       "M": 100,      "c": 2},
    },

    # =======================
    # PRODUITS LOCAUX
    # =======================

    "huile_palme": {
        "source": "Estimation V1 - Aucune norme officielle harmonisee",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 10000,    "M": 100000,   "c": 2},
        "levures_moisissures":   {"n": 5, "m": 100,      "M": 1000,     "c": 2},
    },

    "fromage_local": {
        "source": "Estimation V1 - Aucune norme officielle harmonisee",
        "unite": "UFC/g",
        "flore_totale":          {"n": 5, "m": 100000,   "M": 1000000,  "c": 2},
        "staphylocoque_aureus":  {"n": 5, "m": 100,      "M": 1000,     "c": 2},
        "listeria":              {"n": 5, "m": 0,        "M": 100,      "c": 0},
        "coliformes":            {"n": 5, "m": 1000,     "M": 10000,    "c": 2},
    },

}


def get_normes(produit):
    """Retourne les normes d'un produit ou None si inconnu"""
    return NORMES.get(produit, None)


def get_source(produit):
    """Retourne la source normative d'un produit"""
    normes = get_normes(produit)
    if normes:
        return normes.get("source", "Source inconnue")
    return "Produit non repertorie"


def get_unite(produit):
    """Retourne l'unité de mesure d'un produit"""
    normes = get_normes(produit)
    if normes:
        return normes.get("unite", "UFC/g")
    return "UFC/g"


def liste_produits():
    """Retourne la liste des produits disponibles"""
    return list(NORMES.keys())


def liste_microorganismes(produit):
    """Retourne la liste des microorganismes pour un produit"""
    normes = get_normes(produit)
    if normes:
        # Exclure les clés non-microorganismes
        cles_meta = {"source", "unite"}
        return [k for k in normes.keys() if k not in cles_meta]
    return []
