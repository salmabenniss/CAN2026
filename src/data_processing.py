"""
Module de traitement des données pour l'analyse CAN 2025
"""

import pandas as pd
import numpy as np
from pathlib import Path


class DataProcessor:
    """Classe pour le traitement des données brutes"""
    
    def __init__(self, data_path: str = "data/raw"):
        self.data_path = Path(data_path)
        self.processed_path = Path("data/processed")
        self.processed_path.mkdir(parents=True, exist_ok=True)
    
    def load_data(self, filename: str) -> pd.DataFrame:
        """Charge un fichier de données"""
        file_path = self.data_path / filename
        
        if file_path.suffix == '.csv':
            return pd.read_csv(file_path)
        elif file_path.suffix in ['.xlsx', '.xls']:
            return pd.read_csv(file_path)
        else:
            raise ValueError(f"Format de fichier non supporté: {file_path.suffix}")
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Nettoie les données"""
        # Suppression des doublons
        df = df.drop_duplicates()
        
        # Gestion des valeurs manquantes
        # TODO: Adapter selon vos besoins
        # df = df.dropna(subset=['colonne_importante'])
        # df = df.fillna(method='ffill')
        
        return df
    
    def save_processed_data(self, df: pd.DataFrame, filename: str):
        """Sauvegarde les données traitées"""
        output_path = self.processed_path / filename
        df.to_csv(output_path, index=False)
        print(f"Données sauvegardées: {output_path}")


if __name__ == "__main__":
    # Exemple d'utilisation
    processor = DataProcessor()
    # df = processor.load_data("matches.csv")
    # df_clean = processor.clean_data(df)
    # processor.save_processed_data(df_clean, "matches_clean.csv")

