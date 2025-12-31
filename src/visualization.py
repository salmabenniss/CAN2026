"""
Module de visualisation pour l'analyse CAN 2025
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from typing import Optional
import pandas as pd


class Visualizer:
    """Classe pour créer des visualisations"""
    
    def __init__(self, style: str = 'seaborn-v0_8'):
        plt.style.use(style)
        sns.set_palette("husl")
        self.figsize = (12, 6)
    
    def plot_correlation_matrix(self, df: pd.DataFrame, figsize: tuple = (10, 8)):
        """Affiche la matrice de corrélation"""
        plt.figure(figsize=figsize)
        correlation = df.select_dtypes(include=[np.number]).corr()
        sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=1, cbar_kws={"shrink": 0.8})
        plt.title('Matrice de Corrélation')
        plt.tight_layout()
        return plt.gcf()
    
    def plot_distribution(self, df: pd.DataFrame, column: str, bins: int = 30):
        """Affiche la distribution d'une variable"""
        plt.figure(figsize=self.figsize)
        df[column].hist(bins=bins, edgecolor='black')
        plt.title(f'Distribution de {column}')
        plt.xlabel(column)
        plt.ylabel('Fréquence')
        plt.tight_layout()
        return plt.gcf()
    
    def plot_time_series(self, df: pd.DataFrame, date_col: str, value_col: str):
        """Affiche une série temporelle avec Plotly"""
        fig = px.line(df, x=date_col, y=value_col, 
                     title=f'Évolution de {value_col} dans le temps')
        return fig
    
    def plot_feature_importance(self, importance_dict: dict, top_n: int = 10):
        """Affiche l'importance des features"""
        sorted_features = sorted(importance_dict.items(), 
                                key=lambda x: x[1], reverse=True)[:top_n]
        features, importances = zip(*sorted_features)
        
        plt.figure(figsize=(10, 6))
        plt.barh(range(len(features)), importances)
        plt.yticks(range(len(features)), features)
        plt.xlabel('Importance')
        plt.title(f'Top {top_n} Features les plus importantes')
        plt.tight_layout()
        return plt.gcf()


if __name__ == "__main__":
    # Exemple d'utilisation
    viz = Visualizer()
    # fig = viz.plot_correlation_matrix(df)

