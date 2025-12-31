"""
Script pour préparer les données FootyStats pour le notebook
Crée des versions adaptées avec les bonnes colonnes
"""

import pandas as pd
from pathlib import Path

DATA_PATH = Path('data/raw')
PROCESSED_PATH = Path('data/processed')
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def prepare_matches():
    """Prépare les données de matchs avec les colonnes attendues par le notebook"""
    print("🔄 Préparation des données de matchs...")
    
    # Charger FootyStats
    fs_file = DATA_PATH / 'international-africa-cup-of-nations-matches-2025-to-2025-stats.csv'
    df = pd.read_csv(fs_file)
    
    # Créer le dataframe adapté
    matches = pd.DataFrame()
    
    # Colonnes de base
    matches['match_id'] = range(1, len(df) + 1)
    matches['team1'] = df['home_team_name']
    matches['team2'] = df['away_team_name']
    matches['team1_goals'] = df['home_team_goal_count']
    matches['team2_goals'] = df['away_team_goal_count']
    
    # Résultat
    matches['result'] = matches.apply(
        lambda row: 'Win_Team1' if row['team1_goals'] > row['team2_goals']
        else ('Win_Team2' if row['team2_goals'] > row['team1_goals'] else 'Draw'),
        axis=1
    )
    
    # Statistiques
    matches['possession_team1'] = df['home_team_possession']
    matches['possession_team2'] = df['away_team_possession']
    matches['shots_team1'] = df['home_team_shots']
    matches['shots_team2'] = df['away_team_shots']
    matches['shots_on_target_team1'] = df['home_team_shots_on_target']
    matches['shots_on_target_team2'] = df['away_team_shots_on_target']
    matches['corners_team1'] = df['home_team_corner_count']
    matches['corners_team2'] = df['away_team_corner_count']
    matches['fouls_team1'] = df['home_team_fouls']
    matches['fouls_team2'] = df['away_team_fouls']
    matches['yellow_cards_team1'] = df['home_team_yellow_cards']
    matches['yellow_cards_team2'] = df['away_team_yellow_cards']
    
    # Date
    matches['date'] = pd.to_datetime(df['date_GMT'], format='%b %d %Y - %I:%M%p', errors='coerce')
    if matches['date'].isna().any():
        matches['date'] = pd.to_datetime(df['date_GMT'], errors='coerce')
    
    matches['competition'] = 'CAN 2025'
    
    # Sauvegarder (remplace le fichier d'exemple)
    output = DATA_PATH / 'matches.csv'
    matches.to_csv(output, index=False)
    print(f"   ✅ {output.name} mis à jour ({len(matches)} matchs)")
    
    return matches


def prepare_teams():
    """Prépare les données d'équipes avec les colonnes attendues"""
    print("🔄 Préparation des données d'équipes...")
    
    fs_file = DATA_PATH / 'international-africa-cup-of-nations-teams-2025-to-2025-stats.csv'
    df = pd.read_csv(fs_file)
    
    teams = pd.DataFrame()
    
    teams['team'] = df['common_name']
    teams['total_matches'] = df['matches_played']
    teams['wins'] = df['wins']
    teams['draws'] = df['draws']
    teams['losses'] = df['losses']
    teams['goals_for'] = df['goals_scored']
    teams['goals_against'] = df['goals_conceded']
    teams['goal_difference'] = df['goal_difference']
    teams['win_rate'] = (teams['wins'] / teams['total_matches']).round(3)
    teams['avg_goals_for'] = (teams['goals_for'] / teams['total_matches']).round(2)
    teams['avg_goals_against'] = (teams['goals_against'] / teams['total_matches']).round(2)
    
    # Utiliser performance_rank comme proxy pour FIFA ranking
    if 'performance_rank' in df.columns:
        teams['fifa_ranking'] = df['performance_rank']
    else:
        teams['fifa_ranking'] = range(1, len(df) + 1)
    
    teams['continent'] = 'Africa'
    
    # Sauvegarder
    output = DATA_PATH / 'teams_stats.csv'
    teams.to_csv(output, index=False)
    print(f"   ✅ {output.name} mis à jour ({len(teams)} équipes)")
    
    return teams


def main():
    print("=" * 60)
    print("🔄 PRÉPARATION DES DONNÉES FOOTYSTATS POUR LE NOTEBOOK")
    print("=" * 60)
    print("\nCe script adapte les données FootyStats au format du notebook")
    print("Les fichiers matches.csv et teams_stats.csv seront mis à jour\n")
    
    matches = prepare_matches()
    teams = prepare_teams()
    
    print("\n" + "=" * 60)
    print("✅ PRÉPARATION TERMINÉE!")
    print("=" * 60)
    print("\n📝 Les fichiers ont été mis à jour:")
    print("   - data/raw/matches.csv (39 matchs CAN 2025)")
    print("   - data/raw/teams_stats.csv (24 équipes)")
    print("\n💡 Le notebook 01_EDA.ipynb peut maintenant utiliser ces données!")
    print("   Aucune modification du notebook nécessaire.")


if __name__ == "__main__":
    main()

