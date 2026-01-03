"""
Script pour créer des données de matchs par tranches de 20 minutes
Simule l'évolution d'un match pour entraîner le modèle temps réel
"""

import pandas as pd
import numpy as np
from pathlib import Path
import random

DATA_PATH = Path('data/raw')
PROCESSED_PATH = Path('data/processed')
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

# Créer dossier pour données par période
PERIODS_PATH = Path('data/processed/match_periods')
PERIODS_PATH.mkdir(parents=True, exist_ok=True)


def simulate_match_evolution(match_row):
    """
    Simule l'évolution d'un match par tranches de 20 minutes
    Basé sur les statistiques finales du match
    """
    periods = []
    
    # Périodes: 0-20, 20-40, 40-60, 60-80, 80-90
    period_names = ['0-20', '20-40', '40-60', '60-80', '80-90']
    period_durations = [20, 20, 20, 20, 10]  # minutes
    
    # Statistiques finales
    final_goals_team1 = match_row['team1_goals']
    final_goals_team2 = match_row['team2_goals']
    final_possession_team1 = match_row['possession_team1']
    final_possession_team2 = match_row['possession_team2']
    final_shots_team1 = match_row['shots_team1']
    final_shots_team2 = match_row['shots_team2']
    final_shots_on_target_team1 = match_row['shots_on_target_team1']
    final_shots_on_target_team2 = match_row['shots_on_target_team2']
    final_corners_team1 = match_row['corners_team1']
    final_corners_team2 = match_row['corners_team2']
    final_fouls_team1 = match_row['fouls_team1']
    final_fouls_team2 = match_row['fouls_team2']
    final_yellow_cards_team1 = match_row['yellow_cards_team1']
    final_yellow_cards_team2 = match_row['yellow_cards_team2']
    
    # Simuler la progression (distribution progressive)
    cumulative_goals_team1 = 0
    cumulative_goals_team2 = 0
    
    for i, (period_name, duration) in enumerate(zip(period_names, period_durations)):
        # Progression cumulative (approximation linéaire avec variation aléatoire)
        progress = (i + 1) / len(period_names)
        
        # Buts (distribution non-linéaire - plus de buts en fin de match)
        # Utiliser une distribution qui favorise les buts en 2ème mi-temps
        if i < 2:  # Première mi-temps (0-40min)
            goal_probability = 0.3
        else:  # Deuxième mi-temps (40-90min)
            goal_probability = 0.7
        
        # Simuler buts pour cette période
        period_goals_team1 = 0
        period_goals_team2 = 0
        
        if random.random() < goal_probability * (final_goals_team1 / max(1, sum(period_durations) / 90)):
            if cumulative_goals_team1 < final_goals_team1:
                period_goals_team1 = 1
                cumulative_goals_team1 += 1
        
        if random.random() < goal_probability * (final_goals_team2 / max(1, sum(period_durations) / 90)):
            if cumulative_goals_team2 < final_goals_team2:
                period_goals_team2 = 1
                cumulative_goals_team2 += 1
        
        # Statistiques cumulatives (approximation proportionnelle)
        time_factor = sum(period_durations[:i+1]) / 90
        
        period_data = {
            'match_id': match_row['match_id'],
            'team1': match_row['team1'],
            'team2': match_row['team2'],
            'period': period_name,
            'minutes_elapsed': sum(period_durations[:i+1]),
            'duration': duration,
            
            # Score cumulatif
            'goals_team1_cumulative': cumulative_goals_team1,
            'goals_team2_cumulative': cumulative_goals_team2,
            'goals_team1_period': period_goals_team1,
            'goals_team2_period': period_goals_team2,
            'goal_difference': cumulative_goals_team1 - cumulative_goals_team2,
            
            # Possession (légère variation autour de la moyenne)
            'possession_team1': final_possession_team1 + np.random.normal(0, 5),
            'possession_team2': final_possession_team2 + np.random.normal(0, 5),
            
            # Tirs (cumulatifs proportionnels)
            'shots_team1_cumulative': int(final_shots_team1 * time_factor * np.random.uniform(0.8, 1.2)),
            'shots_team2_cumulative': int(final_shots_team2 * time_factor * np.random.uniform(0.8, 1.2)),
            'shots_on_target_team1_cumulative': int(final_shots_on_target_team1 * time_factor * np.random.uniform(0.8, 1.2)),
            'shots_on_target_team2_cumulative': int(final_shots_on_target_team2 * time_factor * np.random.uniform(0.8, 1.2)),
            
            # Corners (cumulatifs)
            'corners_team1_cumulative': int(final_corners_team1 * time_factor * np.random.uniform(0.8, 1.2)),
            'corners_team2_cumulative': int(final_corners_team2 * time_factor * np.random.uniform(0.8, 1.2)),
            
            # Fautes (cumulatives, plus en fin de match)
            'fouls_team1_cumulative': int(final_fouls_team1 * time_factor * np.random.uniform(0.9, 1.1)),
            'fouls_team2_cumulative': int(final_fouls_team2 * time_factor * np.random.uniform(0.9, 1.1)),
            
            # Cartons (cumulatifs, peuvent augmenter en fin de match)
            'yellow_cards_team1_cumulative': min(final_yellow_cards_team1, 
                                                 int(final_yellow_cards_team1 * time_factor * np.random.uniform(0.7, 1.3))),
            'yellow_cards_team2_cumulative': min(final_yellow_cards_team2,
                                                 int(final_yellow_cards_team2 * time_factor * np.random.uniform(0.7, 1.3))),
            
            # Résultat final (connu)
            'final_result': match_row['result'],
            'final_goals_team1': final_goals_team1,
            'final_goals_team2': final_goals_team2,
        }
        
        periods.append(period_data)
    
    return pd.DataFrame(periods)


def create_periods_dataset():
    """Crée le dataset complet avec toutes les périodes de tous les matchs"""
    print("=" * 60)
    print("🔄 CRÉATION DU DATASET PAR TRANCHES DE 20 MINUTES")
    print("=" * 60)
    
    # Charger les matchs
    matches_file = DATA_PATH / 'matches.csv'
    if not matches_file.exists():
        print(f"❌ Fichier non trouvé: {matches_file}")
        return None
    
    matches_df = pd.read_csv(matches_file)
    print(f"📖 {len(matches_df)} matchs chargés")
    
    # Créer les périodes pour chaque match
    all_periods = []
    
    for idx, match in matches_df.iterrows():
        periods = simulate_match_evolution(match)
        all_periods.append(periods)
        
        if (idx + 1) % 10 == 0:
            print(f"   ✅ {idx + 1}/{len(matches_df)} matchs traités")
    
    # Combiner tous les périodes
    periods_df = pd.concat(all_periods, ignore_index=True)
    
    print(f"\n✅ Dataset créé: {len(periods_df)} périodes")
    print(f"   ({len(periods_df) / len(matches_df):.1f} périodes par match en moyenne)")
    
    # Sauvegarder
    output_file = PROCESSED_PATH / 'match_periods.csv'
    periods_df.to_csv(output_file, index=False)
    print(f"💾 Sauvegardé: {output_file}")
    
    # Aperçu
    print("\n📊 Aperçu des données:")
    print(periods_df.head(10))
    
    # Statistiques
    print("\n📈 Statistiques:")
    print(f"   Périodes par match: {periods_df.groupby('match_id').size().describe()}")
    print(f"   Distribution des périodes: {periods_df['period'].value_counts().to_dict()}")
    
    return periods_df


def main():
    """Fonction principale"""
    np.random.seed(42)
    random.seed(42)
    
    periods_df = create_periods_dataset()
    
    if periods_df is not None:
        print("\n" + "=" * 60)
        print("✅ CRÉATION TERMINÉE!")
        print("=" * 60)
        print("\n💡 Prochaines étapes:")
        print("   1. Examiner les données: data/processed/match_periods.csv")
        print("   2. Créer les features pour le modèle")
        print("   3. Entraîner le modèle de prédiction")


if __name__ == "__main__":
    main()

