"""
Démonstration du modèle de prédiction en temps réel
Simule l'évolution des prédictions pendant un match
"""

import sys
from pathlib import Path
sys.path.append('src')

import pandas as pd
import numpy as np
from prediction_api import RealtimePredictionAPI

DATA_PATH = Path('../data/raw')
PROCESSED_PATH = Path('../data/processed')
MODEL_PATH = Path('models/saved_models/realtime_model.pkl')


def demo_match_prediction():
    """Démonstration complète du système de prédiction"""
    print("=" * 70)
    print("🎯 DÉMONSTRATION - MODÈLE DE PRÉDICTION EN TEMPS RÉEL")
    print("=" * 70)
    
    # Charger les données
    print("\n📖 Chargement des données...")
    periods_df = pd.read_csv(PROCESSED_PATH / 'match_periods.csv')
    teams_df = pd.read_csv(DATA_PATH / 'teams_stats.csv')
    
    # Charger le modèle
    print("🤖 Chargement du modèle...")
    api = RealtimePredictionAPI(model_path=MODEL_PATH)
    
    # Choisir un match à analyser
    match_id = 1
    match_data = periods_df[periods_df['match_id'] == match_id].iloc[0]
    team1 = match_data['team1']
    team2 = match_data['team2']
    
    print(f"\n⚽ Match analysé: {team1} vs {team2}")
    print(f"   Résultat final: {match_data['final_goals_team1']}-{match_data['final_goals_team2']}")
    print(f"   Résultat: {match_data['final_result']}")
    
    # Prédiction pré-match
    print("\n" + "=" * 70)
    print("📊 PRÉDICTION PRÉ-MATCH (avant le début)")
    print("=" * 70)
    pred_pre = api.predict_pre_match(team1, team2, teams_df)
    print(f"\n   Probabilité {team1} gagne: {pred_pre['prob_win_team1']:.1%}")
    print(f"   Probabilité Match Nul:     {pred_pre['prob_draw']:.1%}")
    print(f"   Probabilité {team2} gagne: {pred_pre['prob_win_team2']:.1%}")
    print(f"   Prédiction: {pred_pre['prediction']} (confiance: {pred_pre['confidence']:.1%})")
    
    # Évolution pendant le match
    print("\n" + "=" * 70)
    print("📈 ÉVOLUTION DES PRÉDICTIONS PENDANT LE MATCH")
    print("=" * 70)
    evolution = api.simulate_match_evolution(match_id, periods_df, teams_df)
    
    print("\n   Période | Score | Prob Team1 | Prob Draw | Prob Team2 | Prédiction | Confiance")
    print("   " + "-" * 70)
    for _, row in evolution.iterrows():
        print(f"   {row['period']:7s} | {row['current_score']:5s} | "
              f"{row['prob_win_team1']:10.1%} | {row['prob_draw']:9.1%} | "
              f"{row['prob_win_team2']:10.1%} | {row['prediction']:10s} | "
              f"{row['confidence']:9.1%}")
    
    # Analyse de l'évolution
    print("\n" + "=" * 70)
    print("💡 ANALYSE")
    print("=" * 70)
    
    initial_pred = evolution.iloc[0]
    final_pred = evolution.iloc[-1]
    
    print(f"\n   Au début (0-20min):")
    print(f"      - Prédiction: {initial_pred['prediction']}")
    print(f"      - Confiance: {initial_pred['confidence']:.1%}")
    
    print(f"\n   À la fin (80-90min):")
    print(f"      - Prédiction: {final_pred['prediction']}")
    print(f"      - Confiance: {final_pred['confidence']:.1%}")
    
    confidence_change = final_pred['confidence'] - initial_pred['confidence']
    print(f"\n   Amélioration de la confiance: {confidence_change:+.1%}")
    
    # Vérifier si la prédiction finale est correcte
    actual_result = match_data['final_result']
    predicted_result = final_pred['prediction']
    
    result_map = {
        'Win Team1': 'Win_Team1',
        'Draw': 'Draw',
        'Win Team2': 'Win_Team2'
    }
    
    is_correct = (result_map[predicted_result] == actual_result)
    print(f"\n   ✅ Prédiction finale correcte: {is_correct}")
    
    print("\n" + "=" * 70)
    print("✅ DÉMONSTRATION TERMINÉE")
    print("=" * 70)


if __name__ == "__main__":
    demo_match_prediction()

