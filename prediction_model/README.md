# 🎯 Modèle de Prédiction en Temps Réel - CAN 2025

## 📋 Description

Système de prédiction qui estime la probabilité de victoire de chaque équipe **pendant un match en cours**, avec mise à jour toutes les 20 minutes.

## 🏗️ Architecture

### Concept
1. **Prédiction Pré-Match**: Basée sur l'historique des équipes
2. **Mise à jour Dynamique**: Toutes les 20 minutes avec les stats du match
3. **Features Multiples**: Possession, tirs, cartons, score, force des équipes, etc.

### Workflow
```
Début Match (t=0)
  ↓ Prédiction initiale (historique)
  ↓
t=20min → Mise à jour avec stats 0-20min
  ↓
t=40min → Mise à jour avec stats 0-40min
  ↓
t=60min → Mise à jour avec stats 0-60min
  ↓
t=80min → Mise à jour avec stats 0-80min
  ↓
Fin Match
```

## 📁 Structure

```
prediction_model/
├── notebooks/
│   ├── 01_Feature_Engineering.ipynb    # Création des features
│   └── 02_Realtime_Model.ipynb          # Entraînement du modèle
├── src/
│   ├── feature_engineering.py           # Feature engineering
│   ├── realtime_model.py                # Modèle ML
│   └── prediction_api.py                 # API pour prédictions
├── models/
│   └── saved_models/                     # Modèles entraînés
└── demo_realtime_prediction.py          # Démonstration
```

## 🚀 Utilisation

### 1. Créer les données par périodes
```bash
python ../src/create_match_periods_data.py
```

### 2. Entraîner le modèle
```bash
jupyter notebook notebooks/02_Realtime_Model.ipynb
```

### 3. Tester le modèle
```bash
python demo_realtime_prediction.py
```

## 📊 Features Utilisées

### Features Pré-Match (statiques)
- Taux de victoire des équipes
- Buts marqués/encaissés (moyennes)
- Classement FIFA
- Force relative des équipes

### Features Temps Réel (dynamiques)
- Score actuel et différence
- Possession
- Tirs (totaux, cadrés, efficacité)
- Corners
- Cartons jaunes/rouges
- Fautes
- Temps écoulé (normalisé)
- Période du match (1ère/2ème mi-temps, fin de match)

## 🎯 Modèles Disponibles

- **Random Forest** (recommandé)
- **Gradient Boosting**
- **Logistic Regression**

## 📈 Métriques d'Évaluation

- Accuracy
- Log Loss
- Classification Report
- Matrice de Confusion
- Feature Importance

## 💡 Exemple d'Utilisation

```python
from prediction_api import RealtimePredictionAPI

# Charger l'API
api = RealtimePredictionAPI(model_path='models/saved_models/realtime_model.pkl')

# Prédiction pré-match
pred = api.predict_pre_match('Morocco', 'Comoros', teams_df)
print(f"Probabilité Morocco gagne: {pred['prob_win_team1']:.1%}")

# Prédiction pendant le match (à la 40ème minute)
pred_40min = api.predict_during_match(match_id=1, period='20-40', 
                                      periods_df=periods_df, teams_df=teams_df)
print(f"Score actuel: {pred_40min['current_score']}")
print(f"Probabilité Morocco gagne: {pred_40min['prob_win_team1']:.1%}")
```

## 🔄 Prochaines Améliorations

- [ ] Ajouter données de blessures
- [ ] Intégrer xG (Expected Goals)
- [ ] Modèle séquentiel (LSTM) pour capturer l'évolution
- [ ] Interface web pour visualisation en temps réel
- [ ] API REST pour intégration

