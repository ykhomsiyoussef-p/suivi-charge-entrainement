"""
Génère un jeu de données simulé : séances d'entraînement de 12 joueurs
sur 16 semaines.

Pour chaque séance : durée (minutes) et RPE (effort perçu de 1 à 10,
échelle de Borg CR-10). Les données sont SIMULÉES.

Utilisation :  python data/generer_donnees.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)

joueurs = [f"Joueur_{i:02d}" for i in range(1, 13)]
postes = ["Gardien", "Défenseur", "Défenseur", "Défenseur", "Défenseur", "Milieu",
          "Milieu", "Milieu", "Milieu", "Attaquant", "Attaquant", "Attaquant"]

debut = pd.Timestamp("2025-07-07")  # un lundi
jours_seance = [0, 1, 3, 4]  # lundi, mardi, jeudi, vendredi
semaines = 16

# Semaines de « pic » de charge pour certains joueurs (pour créer des situations à risque)
pics = {"Joueur_04": [9, 10], "Joueur_07": [12], "Joueur_10": [6, 7], "Joueur_11": [13, 14]}

lignes = []
for joueur, poste in zip(joueurs, postes):
    for s in range(semaines):
        # Préparation progressive sur les 4 premières semaines, puis semaines légères régulières
        facteur = 0.7 + 0.075 * min(s, 4)
        if s in (8, 15):
            facteur *= 0.7
        if s in pics.get(joueur, []):
            facteur *= 1.6
        for j in jours_seance:
            # Un joueur manque parfois une séance (5 %)
            if rng.random() < 0.05:
                continue
            duree = int(np.clip(rng.normal(75 * facteur, 10), 30, 140))
            rpe = int(np.clip(round(rng.normal(5.5 * min(facteur, 1.3), 1.2)), 1, 10))
            lignes.append({
                "date": (debut + pd.Timedelta(weeks=s, days=j)).date(),
                "joueur": joueur,
                "poste": poste,
                "duree_min": duree,
                "rpe": rpe,
            })

df = pd.DataFrame(lignes).sort_values(["date", "joueur"])
sortie = Path(__file__).parent / "seances.csv"
df.to_csv(sortie, index=False)
print(f"{len(df)} séances enregistrées dans {sortie.name}")
