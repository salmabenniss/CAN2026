"""
Feature Engineering pour le modèle de prédiction en temps réel
"""

import pandas as pd
import numpy as np
from pathlib import Path


class FeatureEngineer:
    """Classe pour créer les features pour le modèle de prédiction"""
    
    def __init__(self):
        self.features_created = []
    
    def create_pre_match_features(self, matches_df, teams_df):
        """
        Crée les features pré-match (avant le début du match)
        Basées sur l'historique et les statistiques des équipes
        """
        features = matches_df.copy()
        
        # Joindre les statistiques des équipes
        features = features.merge(
            teams_df[['team', 'win_rate', 'avg_goals_for', 'avg_goals_against', 
                     'fifa_ranking', 'total_matches']],
            left_on='team1', right_on='team', how='left', suffixes=('', '_team1')
        )
        features = features.merge(
            teams_df[['team', 'win_rate', 'avg_goals_for', 'avg_goals_against', 
                     'fifa_ranking', 'total_matches']],
            left_on='team2', right_on='team', how='left', suffixes=('', '_team2')
        )
        
        # Features de différence
        features['win_rate_diff'] = features['win_rate'] - features['win_rate_team2']
        features['avg_goals_for_diff'] = features['avg_goals_for'] - features['avg_goals_for_team2']
        features['avg_goals_against_diff'] = features['avg_goals_against'] - features['avg_goals_against_team2']
        features['fifa_ranking_diff'] = features['fifa_ranking_team2'] - features['fifa_ranking']  # Plus bas = mieux
        
        # Features de ratio
        features['goals_for_ratio'] = features['avg_goals_for'] / (features['avg_goals_for_team2'] + 0.1)
        features['goals_against_ratio'] = features['avg_goals_against'] / (features['avg_goals_against_team2'] + 0.1)
        
        # Force relative
        features['team_strength'] = (
            features['win_rate'] * 0.4 +
            (features['avg_goals_for'] / 3) * 0.3 +
            ((100 - features['fifa_ranking']) / 100) * 0.3
        )
        features['team_strength_diff'] = features['team_strength'] - features['team_strength_team2']
        
        # Nettoyer les colonnes temporaires
        features = features.drop(columns=['team', 'team_team2'], errors='ignore')
        
        return features
    
    def create_realtime_features(self, periods_df, teams_df):
        """
        Crée les features en temps réel (pendant le match)
        Basées sur les statistiques cumulatives jusqu'à la période actuelle
        """
        features = periods_df.copy()
        
        # Joindre les statistiques des équipes
        features = features.merge(
            teams_df[['team', 'win_rate', 'avg_goals_for', 'avg_goals_against', 'fifa_ranking']],
            left_on='team1', right_on='team', how='left', suffixes=('', '_team1')
        )
        features = features.merge(
            teams_df[['team', 'win_rate', 'avg_goals_for', 'avg_goals_against', 'fifa_ranking']],
            left_on='team2', right_on='team', how='left', suffixes=('', '_team2')
        )
        
        # Features de score actuel
        features['score_advantage'] = features['goals_team1_cumulative'] - features['goals_team2_cumulative']
        features['is_leading'] = (features['score_advantage'] > 0).astype(int)
        features['is_drawing'] = (features['score_advantage'] == 0).astype(int)
        features['is_losing'] = (features['score_advantage'] < 0).astype(int)
        
        # Features de possession
        features['possession_diff'] = features['possession_team1'] - features['possession_team2']
        features['possession_advantage'] = (features['possession_team1'] > features['possession_team2']).astype(int)
        
        # Features de tirs
        features['shots_diff'] = features['shots_team1_cumulative'] - features['shots_team2_cumulative']
        features['shots_on_target_diff'] = features['shots_on_target_team1_cumulative'] - features['shots_on_target_team2_cumulative']
        features['shot_efficiency_team1'] = (
            features['goals_team1_cumulative'] / (features['shots_team1_cumulative'] + 0.1)
        )
        features['shot_efficiency_team2'] = (
            features['goals_team2_cumulative'] / (features['shots_team2_cumulative'] + 0.1)
        )
        
        # Features de corners
        features['corners_diff'] = features['corners_team1_cumulative'] - features['corners_team2_cumulative']
        
        # Features de discipline
        features['yellow_cards_diff'] = features['yellow_cards_team1_cumulative'] - features['yellow_cards_team2_cumulative']
        features['fouls_diff'] = features['fouls_team1_cumulative'] - features['fouls_team2_cumulative']
        
        # Features temporelles
        features['time_elapsed_norm'] = features['minutes_elapsed'] / 90  # Normalisé 0-1
        features['is_first_half'] = (features['minutes_elapsed'] <= 45).astype(int)
        features['is_second_half'] = (features['minutes_elapsed'] > 45).astype(int)
        features['is_final_10min'] = (features['minutes_elapsed'] >= 80).astype(int)
        
        # Momentum (tendance récente)
        # Pour chaque match, calculer la tendance des dernières périodes
        features['momentum_goals'] = features.groupby('match_id')['goals_team1_cumulative'].diff().fillna(0)
        
        # Features pré-match (force des équipes)
        features['win_rate_diff'] = features['win_rate'] - features['win_rate_team2']
        features['avg_goals_for_diff'] = features['avg_goals_for'] - features['avg_goals_for_team2']
        features['avg_goals_against_diff'] = features['avg_goals_against'] - features['avg_goals_against_team2']
        features['fifa_ranking_diff'] = features['fifa_ranking_team2'] - features['fifa_ranking']
        
        # Features de ratio
        features['goals_for_ratio'] = features['avg_goals_for'] / (features['avg_goals_for_team2'] + 0.1)
        
        # Force relative
        features['team_strength'] = (
            features['win_rate'] * 0.4 +
            (features['avg_goals_for'] / 3) * 0.3 +
            ((100 - features['fifa_ranking']) / 100) * 0.3
        )
        features['team_strength_team2'] = (
            features['win_rate_team2'] * 0.4 +
            (features['avg_goals_for_team2'] / 3) * 0.3 +
            ((100 - features['fifa_ranking_team2']) / 100) * 0.3
        )
        features['team_strength_diff'] = features['team_strength'] - features['team_strength_team2']
        
        # Nettoyer
        features = features.drop(columns=['team', 'team_team2'], errors='ignore')
        
        return features
    
    def create_target_variable(self, df, is_realtime=False):
        """
        Crée la variable cible pour le modèle
        Pour pré-match: résultat final
        Pour temps réel: résultat final (mais prédit à différents moments)
        """
        if 'final_result' in df.columns:
            # Créer 3 classes: Win_Team1, Draw, Win_Team2
            df['target'] = df['final_result'].map({
                'Win_Team1': 0,
                'Draw': 1,
                'Win_Team2': 2
            })
        elif 'result' in df.columns:
            df['target'] = df['result'].map({
                'Win_Team1': 0,
                'Draw': 1,
                'Win_Team2': 2
            })
        
        return df
    
    def get_feature_columns(self, include_target=False):
        """Retourne la liste des colonnes de features"""
        base_features = [
            'win_rate_diff', 'avg_goals_for_diff', 'avg_goals_against_diff',
            'fifa_ranking_diff', 'goals_for_ratio', 'team_strength_diff'
        ]
        
        realtime_features = [
            'score_advantage', 'is_leading', 'is_drawing', 'is_losing',
            'possession_diff', 'possession_advantage',
            'shots_diff', 'shots_on_target_diff', 'shot_efficiency_team1',
            'corners_diff', 'yellow_cards_diff', 'fouls_diff',
            'time_elapsed_norm', 'is_first_half', 'is_second_half', 'is_final_10min'
        ]
        
        if include_target:
            return base_features + realtime_features + ['target']
        return base_features + realtime_features


if __name__ == "__main__":
    # Exemple d'utilisation
    from pathlib import Path
    
    DATA_PATH = Path('../../data')
    PROCESSED_PATH = Path('../../data/processed')
    
    engineer = FeatureEngineer()
    
    # Charger les données
    matches = pd.read_csv(DATA_PATH / 'raw/matches.csv')
    teams = pd.read_csv(DATA_PATH / 'raw/teams_stats.csv')
    periods = pd.read_csv(PROCESSED_PATH / 'match_periods.csv')
    
    # Créer les features
    pre_match_features = engineer.create_pre_match_features(matches, teams)
    realtime_features = engineer.create_realtime_features(periods, teams)
    
    print("Features pré-match créées:", pre_match_features.shape)
    print("Features temps réel créées:", realtime_features.shape)

