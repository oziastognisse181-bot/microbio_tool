# reports/pdf_report.py
# Génération rapport PDF professionnel
# Bibliothèque : ReportLab

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,
                                 Paragraph, Spacer)
from datetime import datetime
import os


def generer_pdf(liste, produit, decision):
    """Génère un rapport PDF professionnel organisé par produit"""

    # Dossier output
    os.makedirs("output", exist_ok=True)
    date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    nom_fichier = f"output/rapport_{date_str}.pdf"

    # Document
    doc = SimpleDocTemplate(
        nom_fichier,
        pagesize=A4,
        topMargin=2*cm,
        bottomMargin=2*cm,
        leftMargin=2*cm,
        rightMargin=2*cm
    )

    styles = getSampleStyleSheet()
    elements = []

    # ── TITRE GÉNÉRAL ───────────────────────────────────────────────────────
    titre_style = ParagraphStyle(
        "titre",
        parent=styles["Title"],
        fontSize=16,
        textColor=colors.HexColor("#003366"),
        spaceAfter=0.2*cm
    )
    elements.append(Paragraph("RAPPORT D'ANALYSE MICROBIOLOGIQUE", titre_style))

    date_affichage = datetime.now().strftime("%d/%m/%Y a %H:%M")
    info_style = ParagraphStyle(
        "info",
        parent=styles["Normal"],
        fontSize=10,
        spaceAfter=0.2*cm
    )
    elements.append(Paragraph(f"<b>Date :</b> {date_affichage}", info_style))
    elements.append(Spacer(1, 0.5*cm))

    # ── GROUPER LES ANALYSES PAR PRODUIT ────────────────────────────────────
    groupes = {}
    for a in liste:
        if a.produit not in groupes:
            groupes[a.produit] = []
        groupes[a.produit].append(a)

    # ── STYLES RÉUTILISABLES ────────────────────────────────────────────────
    titre_produit_style = ParagraphStyle(
        "titre_produit",
        parent=styles["Normal"],
        fontSize=12,
        fontName="Helvetica-Bold",
        textColor=colors.white,
        backColor=colors.HexColor("#003366"),
        spaceAfter=0.1*cm,
        spaceBefore=0.3*cm,
        leftIndent=6,
        leading=20
    )

    ref_style = ParagraphStyle(
        "ref",
        parent=styles["Normal"],
        fontSize=9,
        textColor=colors.HexColor("#555555"),
        spaceAfter=0.3*cm,
        leftIndent=4
    )

    decision_conforme_style = ParagraphStyle(
        "decision_conforme",
        parent=styles["Normal"],
        fontSize=11,
        fontName="Helvetica-Bold",
        textColor=colors.HexColor("#006600"),
        spaceAfter=0.4*cm,
        spaceBefore=0.2*cm
    )

    decision_nonconforme_style = ParagraphStyle(
        "decision_nonconforme",
        parent=styles["Normal"],
        fontSize=11,
        fontName="Helvetica-Bold",
        textColor=colors.HexColor("#CC0000"),
        spaceAfter=0.4*cm,
        spaceBefore=0.2*cm
    )

    # ── UNE SECTION PAR PRODUIT ─────────────────────────────────────────────
    for nom_produit, analyses in groupes.items():

        # Titre du produit
        elements.append(Paragraph(f"  Produit : {nom_produit}", titre_produit_style))

        # Référence normative du produit
        elements.append(Paragraph(
            f"Reference normative : {analyses[0].source}",
            ref_style
        ))

        # Tableau des microorganismes
        donnees = [["Microorganisme", "UFC/g", "Unite", "Statut"]]
        for a in analyses:
            donnees.append([
                a.microorganisme,
                f"{a.ufc_g:.2f}",
                a.unite,
                a.statut.upper()
            ])

        tableau = Table(donnees, colWidths=[6*cm, 3.5*cm, 3*cm, 3.5*cm])
        tableau.setStyle(TableStyle([
            # En-tête
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#003366")),
            ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
            ("FONTNAME",   (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE",   (0, 0), (-1, 0), 10),
            ("ALIGN",      (0, 0), (-1, 0), "CENTER"),

            # Corps
            ("FONTSIZE",   (0, 1), (-1, -1), 9),
            ("ALIGN",      (1, 1), (-1, -1), "CENTER"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#EEF2FF")]),

            # Bordures
            ("GRID",       (0, 0), (-1, -1), 0.5, colors.grey),
            ("BOX",        (0, 0), (-1, -1), 1, colors.HexColor("#003366")),
        ]))
        elements.append(tableau)

        # Décision par produit
        non_conforme = any(a.statut == "non_conforme" for a in analyses)
        if non_conforme:
            elements.append(Paragraph(
                "DECISION : NON CONFORME",
                decision_nonconforme_style
            ))
        else:
            elements.append(Paragraph(
                "DECISION : CONFORME",
                decision_conforme_style
            ))

    # ── PIED DE PAGE ────────────────────────────────────────────────────────
    pied_style = ParagraphStyle(
        "pied",
        parent=styles["Normal"],
        fontSize=8,
        textColor=colors.grey
    )
    elements.append(Spacer(1, 0.5*cm))
    elements.append(Paragraph(
        "Document genere automatiquement - Outil d'Analyse Microbiologique v1.0",
        pied_style
    ))

    # Génération
    doc.build(elements)
    print(f"Rapport PDF genere : {nom_fichier}")
    return nom_fichier
