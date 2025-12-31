"""
Script pour adapter les données FootyStats au format utilisé dans le notebook
"""

import pandas as pd
from pathlib import Path

DATA_PATH = Path('data/raw')
PROCESSED_PATH = Path('data/processed')
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def adapt_matches_data():
    """Adapte les données de matchs FootyStats au format du notebook"""
    print("=" * 60)
    print("🔄 ADAPTATION DES DONNÉES DE MATCHS")
    print("=" * 60)
    
    # Charger les données FootyStats
    footystats_file = DATA_PATH / 'international-africa-cup-of-nations-matches-2025-to-2025-stats.csv'
    
    if not footystats_file.exists():
        print(f"❌ Fichier non trouvé: {footystats_file}")
        return None
    
    print(f"📖 Lecture de: {footystats_file.name}")
    df = pd.read_csv(footystats_file)
    print(f"   ✅ {len(df)} matchs chargés")
    
    # Créer un nouveau dataframe avec le format attendu
    matches_adapted = pd.DataFrame()
    
    # Mapping des colonnes
    matches_adapted['match_id'] = range(1, len(df) + 1)
    matches_adapted['team1'] = df['home_team_name']
    matches_adapted['team2'] = df['away_team_name']
    matches_adapted['team1_goals'] = df['home_team_goal_count']
    matches_adapted['team2_goals'] = df['away_team_goal_count']
    
    # Résultat
    matches_adapted['result'] = matches_adapted.apply(
        lambda row: 'Win_Team1' if row['team1_goals'] > row['team2_goals'] 
        else ('Win_Team2' if row['team2_goals'] > row['team1_goals'] else 'Draw'),
        axis=1
    )
    
    # Possession
    matches_adapted['possession_team1'] = df['home_team_possession']
    matches_adapted['possession_team2'] = df['away_team_possession']
    
    # Tirs
    matches_adapted['shots_team1'] = df['home_team_shots']
    matches_adapted['shots_team2'] = df['away_team_shots']
    matches_adapted['shots_on_target_team1'] = df['home_team_shots_on_target']
    matches_adapted['shots_on_target_team2'] = df['away_team_shots_on_target']
    
    # Corners
    matches_adapted['corners_team1'] = df['home_team_corner_count']
    matches_adapted['corners_team2'] = df['away_team_corner_count']
    
    # Fautes et cartons
    matches_adapted['fouls_team1'] = df['home_team_fouls']
    matches_adapted['fouls_team2'] = df['away_team_fouls']
    matches_adapted['yellow_cards_team1'] = df['home_team_yellow_cards']
    matches_adapted['yellow_cards_team2'] = df['away_team_yellow_cards']
    
    # Date
    matches_adapted['date'] = pd.to_datetime(df['date_GMT'], format='%b %d %Y - %I:%M%p', errors='coerce')
    if matches_adapted['date'].isna().any():
        # Essayer un autre format si le premier échoue
        matches_adapted['date'] = pd.to_datetime(df['date_GMT'], errors='coerce')
    
    matches_adapted['competition'] = 'CAN 2025'
    
    # Sauvegarder
    output_file = PROCESSED_PATH / 'matches_footystats.csv'
    matches_adapted.to_csv(output_file, index=False)
    print(f"✅ Données adaptées sauvegardées: {output_file}")
    print(f"   Dimensions: {matches_adapted.shape}")
    
    return matches_adapted


def adapt_teams_data():
    """Adapte les données d'équipes FootyStats au format du notebook"""
    print("\n" + "=" * 60)
    print("🔄 ADAPTATION DES DONNÉES D'ÉQUIPES")
    print("=" * 60)
    
    footystats_file = DATA_PATH / 'international-africa-cup-of-nations-teams-2025-to-2025-stats.csv'
    
    if not footystats_file.exists():
        print(f"❌ Fichier non trouvé: {footystats_file}")
        return None
    
    print(f"📖 Lecture de: {footystats_file.name}")
    df = pd.read_csv(footystats_file)
    print(f"   ✅ {len(df)} équipes chargées")
    
    # Créer un nouveau dataframe avec le format attendu
    teams_adapted = pd.DataFrame()
    
    # Mapping des colonnes
    teams_adapted['team'] = df['common_name']
    teams_adapted['total_matches'] = df['matches_played']
    teams_adapted['wins'] = df['wins']
    teams_adapted['draws'] = df['draws']
    teams_adapted['losses'] = df['losses']
    teams_adapted['goals_for'] = df['goals_scored']
    teams_adapted['goals_against'] = df['goals_conceded']
    teams_adapted['goal_difference'] = df['goal_difference']
    
    # Taux de victoire
    teams_adapted['win_rate'] = (teams_adapted['wins'] / teams_adapted['total_matches']).round(3)
    
    # Moyennes
    teams_adapted['avg_goals_for'] = (teams_adapted['goals_for'] / teams_adapted['total_matches']).round(2)
    teams_adapted['avg_goals_against'] = (teams_adapted['goals_against'] / teams_adapted['total_matches']).round(2)
    
    # Classement FIFA (si disponible, sinon simulation)
    # Note: FootyStats n'a pas toujours le classement FIFA, on peut utiliser performance_rank
    if 'performance_rank' in df.columns:
        teams_adapted['fifa_ranking'] = df['performance_rank']
    else:
        teams_adapted['fifa_ranking'] = range(1, len(df) + 1)  # Placeholder
    
    teams_adapted['continent'] = 'Africa'
    
    # Sauvegarder
    output_file = PROCESSED_PATH / 'teams_footystats.csv'
    teams_adapted.to_csv(output_file, index=False)
    print(f"✅ Données adaptées sauvegardées: {output_file}")
    print(f"   Dimensions: {teams_adapted.shape}")
    
    return teams_adapted


def create_combined_dataset():
    """Crée un dataset combiné avec les vraies données FootyStats"""
    print("\n" + "=" * 60)
    print("🔗 CRÉATION DU DATASET COMBINÉ")
    print("=" * 60)
    
    matches = adapt_matches_data()
    teams = adapt_teams_data()
    
    if matches is not None and teams is not None:
        # Sauvegarder aussi dans raw pour compatibilité avec le notebook
        matches_output = DATA_PATH / 'matches_footystats.csv'
        teams_output = DATA_PATH / 'teams_stats_footystats.csv'
        
        matches.to_csv(matches_output, index=False)
        teams.to_csv(teams_output, index=False)
        
        print(f"\n✅ Fichiers créés:")
        print(f"   - {matches_output}")
        print(f"   - {teams_output}")
        print(f"\n💡 Pour utiliser dans le notebook:")
        print(f"   Modifiez les noms de fichiers dans le notebook:")
        print(f"   matches_df = pd.read_csv('matches_footystats.csv')")
        print(f"   teams_df = pd.read_csv('teams_stats_footystats.csv')")


def main():
    """Fonction principale"""
    print("\n" + "=" * 60)
    print("🔄 ADAPTATION DES DONNÉES FOOTYSTATS")
    print("=" * 60)
    
    create_combined_dataset()
    
    print("\n" + "=" * 60)
    print("✅ ADAPTATION TERMINÉE!")
    print("=" * 60)
    print("\n📝 Prochaines étapes:")
    print("   1. Les données adaptées sont dans data/processed/")
    print("   2. Ouvrez le notebook 01_EDA.ipynb")
    print("   3. Modifiez les noms de fichiers pour utiliser les données FootyStats")
    print("   4. Ou utilisez les fichiers dans data/raw/ directement")


if __name__ == "__main__":
    main()

