"""
Modèle de prédiction en temps réel
Mise à jour des probabilités toutes les 20 minutes pendant un match
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, log_loss
import joblib
from pathlib import Path


class RealtimePredictionModel:
    """Modèle de prédiction qui s'améliore avec le temps écoulé dans le match"""
    
    def __init__(self, model_type='random_forest'):
        """
        Args:
            model_type: 'random_forest', 'gradient_boosting', ou 'logistic'
        """
        self.model_type = model_type
        self.model = None
        self.feature_columns = None
        self.is_trained = False
    
    def _create_model(self):
        """Crée le modèle selon le type"""
        if self.model_type == 'random_forest':
            return RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                n_jobs=-1
            )
        elif self.model_type == 'gradient_boosting':
            return GradientBoostingClassifier(
                n_estimators=100,
                max_depth=5,
                random_state=42
            )
        elif self.model_type == 'logistic':
            return LogisticRegression(
                max_iter=1000,
                random_state=42,
                multi_class='multinomial'
            )
        else:
            raise ValueError(f"Type de modèle inconnu: {self.model_type}")
    
    def train(self, X, y, test_size=0.2):
        """
        Entraîne le modèle
        
        Args:
            X: Features
            y: Target (0=Win_Team1, 1=Draw, 2=Win_Team2)
            test_size: Proportion pour le test set
        """
        print("=" * 60)
        print(f"🎯 ENTRAÎNEMENT DU MODÈLE ({self.model_type})")
        print("=" * 60)
        
        # Split train/test
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        print(f"\n📊 Données:")
        print(f"   Train: {len(X_train)} échantillons")
        print(f"   Test: {len(X_test)} échantillons")
        print(f"   Features: {X_train.shape[1]}")
        
        # Créer et entraîner le modèle
        self.model = self._create_model()
        self.feature_columns = X_train.columns.tolist()
        
        print(f"\n🔄 Entraînement en cours...")
        self.model.fit(X_train, y_train)
        
        # Évaluation
        train_pred = self.model.predict(X_train)
        test_pred = self.model.predict(X_test)
        train_proba = self.model.predict_proba(X_train)
        test_proba = self.model.predict_proba(X_test)
        
        train_acc = accuracy_score(y_train, train_pred)
        test_acc = accuracy_score(y_test, test_pred)
        train_log_loss = log_loss(y_train, train_proba)
        test_log_loss = log_loss(y_test, test_proba)
        
        print(f"\n📈 Résultats:")
        print(f"   Train Accuracy: {train_acc:.3f}")
        print(f"   Test Accuracy: {test_acc:.3f}")
        print(f"   Train Log Loss: {train_log_loss:.3f}")
        print(f"   Test Log Loss: {test_log_loss:.3f}")
        
        # Classification report
        print(f"\n📋 Rapport de classification (Test):")
        print(classification_report(y_test, test_pred, 
                                   target_names=['Win Team1', 'Draw', 'Win Team2']))
        
        # Matrice de confusion
        print(f"\n🔢 Matrice de confusion (Test):")
        cm = confusion_matrix(y_test, test_pred)
        print(cm)
        
        self.is_trained = True
        
        return {
            'train_accuracy': train_acc,
            'test_accuracy': test_acc,
            'train_log_loss': train_log_loss,
            'test_log_loss': test_log_loss
        }
    
    def predict(self, X, return_proba=True):
        """
        Prédit les résultats
        
        Args:
            X: Features
            return_proba: Si True, retourne les probabilités
        
        Returns:
            Prédictions ou probabilités selon return_proba
        """
        if not self.is_trained:
            raise ValueError("Le modèle doit être entraîné avant de prédire")
        
        if return_proba:
            return self.model.predict_proba(X)
        else:
            return self.model.predict(X)
    
    def predict_match(self, match_features, period=None):
        """
        Prédit un match spécifique avec probabilités détaillées
        
        Args:
            match_features: DataFrame avec les features d'un match
            period: Période actuelle (optionnel, pour affichage)
        
        Returns:
            Dict avec probabilités et prédiction
        """
        proba = self.predict(match_features, return_proba=True)[0]
        prediction = self.model.predict(match_features)[0]
        
        result = {
            'prob_win_team1': proba[0],
            'prob_draw': proba[1],
            'prob_win_team2': proba[2],
            'prediction': ['Win Team1', 'Draw', 'Win Team2'][prediction],
            'confidence': max(proba)
        }
        
        if period:
            result['period'] = period
        
        return result
    
    def get_feature_importance(self, top_n=20):
        """Retourne l'importance des features"""
        if not self.is_trained or self.model_type == 'logistic':
            return None
        
        importances = self.model.feature_importances_
        indices = np.argsort(importances)[::-1][:top_n]
        
        importance_df = pd.DataFrame({
            'feature': [self.feature_columns[i] for i in indices],
            'importance': importances[indices]
        })
        
        return importance_df
    
    def save(self, filepath):
        """Sauvegarde le modèle"""
        model_data = {
            'model': self.model,
            'feature_columns': self.feature_columns,
            'model_type': self.model_type,
            'is_trained': self.is_trained
        }
        joblib.dump(model_data, filepath)
        print(f"✅ Modèle sauvegardé: {filepath}")
    
    def load(self, filepath):
        """Charge un modèle sauvegardé"""
        model_data = joblib.load(filepath)
        self.model = model_data['model']
        self.feature_columns = model_data['feature_columns']
        self.model_type = model_data['model_type']
        self.is_trained = model_data['is_trained']
        print(f"✅ Modèle chargé: {filepath}")


if __name__ == "__main__":
    # Exemple d'utilisation
    from feature_engineering import FeatureEngineer
    
    DATA_PATH = Path('../../data')
    PROCESSED_PATH = Path('../../data/processed')
    
    # Charger et préparer les données
    engineer = FeatureEngineer()
    periods = pd.read_csv(PROCESSED_PATH / 'match_periods.csv')
    teams = pd.read_csv(DATA_PATH / 'raw/teams_stats.csv')
    
    # Créer les features
    features_df = engineer.create_realtime_features(periods, teams)
    features_df = engineer.create_target_variable(features_df, is_realtime=True)
    
    # Sélectionner les features
    feature_cols = engineer.get_feature_columns()
    X = features_df[feature_cols].fillna(0)
    y = features_df['target']
    
    # Entraîner le modèle
    model = RealtimePredictionModel(model_type='random_forest')
    results = model.train(X, y)
    
    # Sauvegarder
    model.save('../../models/saved_models/realtime_model.pkl')

