"""
Script pour créer un dataset d'exemple pour le projet CAN 2025
Ce script génère des données réalistes pour commencer l'analyse
"""

import pandas as pd
import numpy as np
from pathlib import Path
import random

# Configuration
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)
random.seed(RANDOM_STATE)

# Équipes africaines participantes (exemple)
TEAMS = [
    'Algérie', 'Maroc', 'Tunisie', 'Égypte', 'Sénégal', 'Côte d\'Ivoire',
    'Nigeria', 'Cameroun', 'Ghana', 'Mali', 'Burkina Faso', 'Guinée',
    'RD Congo', 'Afrique du Sud', 'Angola', 'Cap-Vert', 'Guinée-Bissau',
    'Mauritanie', 'Zambie', 'Tanzanie', 'Namibie', 'Mozambique',
    'Gambie', 'Guinée équatoriale', 'Togo', 'Bénin'
]

# Génération des données de matchs
def generate_matches_data(n_matches=200):
    """Génère des données de matchs réalistes"""
    matches = []
    
    for i in range(n_matches):
        # Sélection aléatoire de deux équipes différentes
        team1, team2 = random.sample(TEAMS, 2)
        
        # Génération de statistiques réalistes
        # Score (basé sur la "force" de l'équipe)
        team1_strength = np.random.normal(0.5, 0.15)
        team2_strength = np.random.normal(0.5, 0.15)
        
        # Probabilité de buts basée sur la force
        team1_goals = np.random.poisson(max(0.5, team1_strength * 2))
        team2_goals = np.random.poisson(max(0.5, team2_strength * 2))
        
        # Statistiques du match
        possession_team1 = np.random.normal(50, 10)
        possession_team2 = 100 - possession_team1
        
        shots_team1 = np.random.poisson(12)
        shots_team2 = np.random.poisson(12)
        
        shots_on_target_team1 = int(shots_team1 * np.random.uniform(0.3, 0.6))
        shots_on_target_team2 = int(shots_team2 * np.random.uniform(0.3, 0.6))
        
        corners_team1 = np.random.poisson(5)
        corners_team2 = np.random.poisson(5)
        
        fouls_team1 = np.random.poisson(12)
        fouls_team2 = np.random.poisson(12)
        
        yellow_cards_team1 = np.random.poisson(2)
        yellow_cards_team2 = np.random.poisson(2)
        
        # Résultat
        if team1_goals > team2_goals:
            result = 'Win_Team1'
        elif team2_goals > team1_goals:
            result = 'Win_Team2'
        else:
            result = 'Draw'
        
        match = {
            'match_id': i + 1,
            'team1': team1,
            'team2': team2,
            'team1_goals': team1_goals,
            'team2_goals': team2_goals,
            'result': result,
            'possession_team1': round(possession_team1, 1),
            'possession_team2': round(possession_team2, 1),
            'shots_team1': shots_team1,
            'shots_team2': shots_team2,
            'shots_on_target_team1': shots_on_target_team1,
            'shots_on_target_team2': shots_on_target_team2,
            'corners_team1': corners_team1,
            'corners_team2': corners_team2,
            'fouls_team1': fouls_team1,
            'fouls_team2': fouls_team2,
            'yellow_cards_team1': yellow_cards_team1,
            'yellow_cards_team2': yellow_cards_team2,
            'date': pd.Timestamp('2024-01-01') + pd.Timedelta(days=random.randint(0, 365)),
            'competition': 'CAN 2025'
        }
        
        matches.append(match)
    
    return pd.DataFrame(matches)


def generate_teams_stats():
    """Génère des statistiques agrégées par équipe"""
    teams_stats = []
    
    for team in TEAMS:
        # Statistiques historiques (simulées)
        total_matches = np.random.randint(50, 150)
        wins = int(total_matches * np.random.uniform(0.3, 0.6))
        draws = int((total_matches - wins) * np.random.uniform(0.2, 0.4))
        losses = total_matches - wins - draws
        
        goals_for = np.random.randint(80, 200)
        goals_against = np.random.randint(50, 150)
        
        win_rate = wins / total_matches if total_matches > 0 else 0
        avg_goals_for = goals_for / total_matches if total_matches > 0 else 0
        avg_goals_against = goals_against / total_matches if total_matches > 0 else 0
        
        team_stat = {
            'team': team,
            'total_matches': total_matches,
            'wins': wins,
            'draws': draws,
            'losses': losses,
            'goals_for': goals_for,
            'goals_against': goals_against,
            'goal_difference': goals_for - goals_against,
            'win_rate': round(win_rate, 3),
            'avg_goals_for': round(avg_goals_for, 2),
            'avg_goals_against': round(avg_goals_against, 2),
            'fifa_ranking': np.random.randint(20, 150),  # Simulation
            'continent': 'Africa'
        }
        
        teams_stats.append(team_stat)
    
    return pd.DataFrame(teams_stats)


def main():
    """Génère tous les fichiers de données"""
    data_path = Path('data/raw')
    data_path.mkdir(parents=True, exist_ok=True)
    
    print("Génération des données d'exemple...")
    
    # Génération des matchs
    print("  - Génération des données de matchs...")
    matches_df = generate_matches_data(n_matches=200)
    matches_df.to_csv(data_path / 'matches.csv', index=False)
    print(f"    ✓ {len(matches_df)} matchs générés")
    
    # Génération des statistiques d'équipes
    print("  - Génération des statistiques d'équipes...")
    teams_df = generate_teams_stats()
    teams_df.to_csv(data_path / 'teams_stats.csv', index=False)
    print(f"    ✓ Statistiques pour {len(teams_df)} équipes générées")
    
    print("\n✅ Données générées avec succès!")
    print(f"   Fichiers créés dans: {data_path}")
    print("\n   Fichiers disponibles:")
    print("   - matches.csv")
    print("   - teams_stats.csv")
    
    # Aperçu des données
    print("\n📊 Aperçu des données de matchs:")
    print(matches_df.head())
    print("\n📊 Aperçu des statistiques d'équipes:")
    print(teams_df.head())


if __name__ == "__main__":
    main()

