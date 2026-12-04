# 🏃 Suivi de la charge d'entraînement (sRPE & ACWR)

Suivi de la charge d'entraînement de 12 joueurs sur 16 semaines pour repérer les **augmentations brusques de charge**, associées à un risque de blessure plus élevé.

![Heatmap ACWR](figures/heatmap.png)

## 🎯 Objectif

Aider un staff technique à répondre rapidement à la question : *« Quels joueurs dois-je surveiller cette semaine ? »*

## 🧮 Méthode

| Indicateur | Calcul |
|---|---|
| Charge d'une séance (sRPE) | durée (min) × RPE (effort perçu, 1 à 10) |
| Charge aiguë | somme de la semaine |
| Charge chronique | moyenne des 4 dernières semaines |
| **ACWR** | charge aiguë / charge chronique |

Zones utilisées : **< 0,8** sous-charge · **0,8 – 1,3** zone confortable · **1,3 – 1,5** attention · **> 1,5** risque.

## 📈 Résultats principaux

- 735 séances analysées pour 12 joueurs.
- **6 alertes** (ACWR > 1,5), concentrées sur 4 joueurs.
- Les semaines allégées (récupération) apparaissent clairement en sous-charge pour tout l'effectif.

## 🛠️ Compétences utilisées

- Manipulation de dates (`to_datetime`, `to_period`)
- Tableaux croisés (`pivot_table`)
- Moyennes glissantes (`rolling`)
- Filtrage et mise en forme (`stack`, `query`)
- Heatmap personnalisée avec Matplotlib (`imshow`, `ListedColormap`)
- Connaissances métier en préparation physique

## 📁 Structure

```
suivi-charge-entrainement/
├── suivi_charge.ipynb        # Notebook principal
├── data/
│   ├── generer_donnees.py    # Script qui crée le jeu de données
│   └── seances.csv           # Données (735 séances)
├── figures/
└── requirements.txt
```

## ▶️ Lancer le projet

```bash
pip install -r requirements.txt
jupyter notebook suivi_charge.ipynb
```

## ℹ️ Remarques

- Les données sont **simulées** (`data/generer_donnees.py`) ; aucun joueur réel.
- L'ACWR est un indicateur **discuté** dans la littérature scientifique. Il doit être complété par d'autres informations (bien-être, sommeil, GPS, avis médical). Ce projet est un exercice d'analyse de données, pas un outil médical.

## 🚀 Pistes d'amélioration

- ACWR avec moyenne exponentielle (EWMA)
- Tableau de bord interactif (Streamlit)
- Rapport d'alertes automatique chaque semaine
