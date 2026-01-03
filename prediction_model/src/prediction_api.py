"""
API/Interface pour faire des prédictions en temps réel
Simule la mise à jour des probabilités toutes les 20 minutes
"""

import pandas as pd
import numpy as np
from pathlib import Path
import joblib
from datetime import datetime


class RealtimePredictionAPI:
    """Interface pour faire des prédictions en temps réel pendant un match"""
    
    def __init__(self, model_path=None):
        """
        Args:
            model_path: Chemin vers le modèle sauvegardé
        """
        self.model = None
        self.feature_engineer = None
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path):
        """Charge le modèle entraîné"""
        model_data = joblib.load(model_path)
        self.model = model_data['model']
        self.feature_columns = model_data['feature_columns']
        print(f"✅ Modèle chargé depuis {model_path}")
    
    def predict_pre_match(self, team1, team2, teams_df):
        """
        Prédiction avant le début du match
        Basée uniquement sur l'historique des équipes
        """
        # Créer features pré-match
        match_data = pd.DataFrame([{
            'team1': team1,
            'team2': team2
        }])
        
        # Joindre stats équipes
        team1_stats = teams_df[teams_df['team'] == team1].iloc[0]
        team2_stats = teams_df[teams_df['team'] == team2].iloc[0]
        
        features = pd.DataFrame([{
            'win_rate_diff': team1_stats['win_rate'] - team2_stats['win_rate'],
            'avg_goals_for_diff': team1_stats['avg_goals_for'] - team2_stats['avg_goals_for'],
            'avg_goals_against_diff': team1_stats['avg_goals_against'] - team2_stats['avg_goals_against'],
            'fifa_ranking_diff': team2_stats['fifa_ranking'] - team1_stats['fifa_ranking'],
            'goals_for_ratio': team1_stats['avg_goals_for'] / (team2_stats['avg_goals_for'] + 0.1),
            'team_strength_diff': (
                (team1_stats['win_rate'] * 0.4 + (team1_stats['avg_goals_for'] / 3) * 0.3) -
                (team2_stats['win_rate'] * 0.4 + (team2_stats['avg_goals_for'] / 3) * 0.3)
            ),
            # Features temps réel à 0 (match pas encore commencé)
            'score_advantage': 0,
            'is_leading': 0,
            'is_drawing': 1,
            'is_losing': 0,
            'possession_diff': 0,
            'possession_advantage': 0,
            'shots_diff': 0,
            'shots_on_target_diff': 0,
            'shot_efficiency_team1': 0,
            'corners_diff': 0,
            'yellow_cards_diff': 0,
            'fouls_diff': 0,
            'time_elapsed_norm': 0,
            'is_first_half': 1,
            'is_second_half': 0,
            'is_final_10min': 0
        }])
        
        # Prédire
        proba = self.model.predict_proba(features)[0]
        
        return {
            'team1': team1,
            'team2': team2,
            'period': 'Pre-Match',
            'prob_win_team1': proba[0],
            'prob_draw': proba[1],
            'prob_win_team2': proba[2],
            'prediction': ['Win Team1', 'Draw', 'Win Team2'][np.argmax(proba)],
            'confidence': max(proba)
        }
    
    def predict_during_match(self, match_id, period, periods_df, teams_df):
        """
        Prédiction pendant le match à une période donnée
        
        Args:
            match_id: ID du match
            period: Période actuelle ('0-20', '20-40', etc.)
            periods_df: DataFrame avec les données par période
            teams_df: DataFrame avec les stats des équipes
        """
        # Récupérer les données de la période
        period_data = periods_df[
            (periods_df['match_id'] == match_id) & 
            (periods_df['period'] == period)
        ]
        
        if len(period_data) == 0:
            raise ValueError(f"Période {period} non trouvée pour le match {match_id}")
        
        period_row = period_data.iloc[0]
        
        # Créer les features
        team1_stats = teams_df[teams_df['team'] == period_row['team1']].iloc[0]
        team2_stats = teams_df[teams_df['team'] == period_row['team2']].iloc[0]
        
        features = pd.DataFrame([{
            # Features pré-match
            'win_rate_diff': team1_stats['win_rate'] - team2_stats['win_rate'],
            'avg_goals_for_diff': team1_stats['avg_goals_for'] - team2_stats['avg_goals_for'],
            'avg_goals_against_diff': team1_stats['avg_goals_against'] - team2_stats['avg_goals_against'],
            'fifa_ranking_diff': team2_stats['fifa_ranking'] - team1_stats['fifa_ranking'],
            'goals_for_ratio': team1_stats['avg_goals_for'] / (team2_stats['avg_goals_for'] + 0.1),
            'team_strength_diff': (
                (team1_stats['win_rate'] * 0.4 + (team1_stats['avg_goals_for'] / 3) * 0.3) -
                (team2_stats['win_rate'] * 0.4 + (team2_stats['avg_goals_for'] / 3) * 0.3)
            ),
            # Features temps réel
            'score_advantage': period_row['goal_difference'],
            'is_leading': 1 if period_row['goal_difference'] > 0 else 0,
            'is_drawing': 1 if period_row['goal_difference'] == 0 else 0,
            'is_losing': 1 if period_row['goal_difference'] < 0 else 0,
            'possession_diff': period_row['possession_team1'] - period_row['possession_team2'],
            'possession_advantage': 1 if period_row['possession_team1'] > period_row['possession_team2'] else 0,
            'shots_diff': period_row['shots_team1_cumulative'] - period_row['shots_team2_cumulative'],
            'shots_on_target_diff': period_row['shots_on_target_team1_cumulative'] - period_row['shots_on_target_team2_cumulative'],
            'shot_efficiency_team1': (
                period_row['goals_team1_cumulative'] / (period_row['shots_team1_cumulative'] + 0.1)
            ),
            'corners_diff': period_row['corners_team1_cumulative'] - period_row['corners_team2_cumulative'],
            'yellow_cards_diff': period_row['yellow_cards_team1_cumulative'] - period_row['yellow_cards_team2_cumulative'],
            'fouls_diff': period_row['fouls_team1_cumulative'] - period_row['fouls_team2_cumulative'],
            'time_elapsed_norm': period_row['minutes_elapsed'] / 90,
            'is_first_half': 1 if period_row['minutes_elapsed'] <= 45 else 0,
            'is_second_half': 1 if period_row['minutes_elapsed'] > 45 else 0,
            'is_final_10min': 1 if period_row['minutes_elapsed'] >= 80 else 0
        }])
        
        # Prédire
        proba = self.model.predict_proba(features)[0]
        
        return {
            'match_id': match_id,
            'team1': period_row['team1'],
            'team2': period_row['team2'],
            'period': period,
            'minutes_elapsed': period_row['minutes_elapsed'],
            'current_score': f"{period_row['goals_team1_cumulative']}-{period_row['goals_team2_cumulative']}",
            'prob_win_team1': proba[0],
            'prob_draw': proba[1],
            'prob_win_team2': proba[2],
            'prediction': ['Win Team1', 'Draw', 'Win Team2'][np.argmax(proba)],
            'confidence': max(proba)
        }
    
    def simulate_match_evolution(self, match_id, periods_df, teams_df):
        """
        Simule l'évolution des prédictions pendant tout un match
        Retourne les prédictions à chaque période
        """
        periods_list = ['0-20', '20-40', '40-60', '60-80', '80-90']
        predictions = []
        
        for period in periods_list:
            try:
                pred = self.predict_during_match(match_id, period, periods_df, teams_df)
                predictions.append(pred)
            except:
                continue
        
        return pd.DataFrame(predictions)


if __name__ == "__main__":
    # Exemple d'utilisation
    DATA_PATH = Path('../../data/raw')
    PROCESSED_PATH = Path('../../data/processed')
    MODEL_PATH = Path('../models/saved_models/realtime_model.pkl')
    
    # Charger les données
    periods_df = pd.read_csv(PROCESSED_PATH / 'match_periods.csv')
    teams_df = pd.read_csv(DATA_PATH / 'teams_stats.csv')
    
    # Créer l'API
    api = RealtimePredictionAPI(model_path=MODEL_PATH)
    
    # Exemple: Prédiction pré-match
    pred_pre = api.predict_pre_match('Morocco', 'Comoros', teams_df)
    print("Prédiction pré-match:", pred_pre)
    
    # Exemple: Évolution pendant le match
    evolution = api.simulate_match_evolution(1, periods_df, teams_df)
    print("\nÉvolution des prédictions:")
    print(evolution[['period', 'current_score', 'prob_win_team1', 'prob_draw', 'prob_win_team2', 'prediction']])

