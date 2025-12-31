"""
Script de test rapide pour vérifier que le notebook fonctionne
"""

import sys
from pathlib import Path

def test_notebook():
    """Teste que toutes les dépendances sont disponibles"""
    print("=" * 60)
    print("🔍 VÉRIFICATION DU NOTEBOOK EDA")
    print("=" * 60)
    
    # Test des imports
    print("\n📦 Test des imports...")
    try:
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        import seaborn as sns
        import plotly.express as px
        import plotly.graph_objects as go
        print("   ✅ Tous les imports réussis")
    except ImportError as e:
        print(f"   ❌ Import manquant: {e}")
        print("   💡 Installez avec: pip install -r requirements.txt")
        return False
    
    # Test des données
    print("\n📊 Test des données...")
    data_path = Path('data/raw')
    matches_file = data_path / 'matches.csv'
    teams_file = data_path / 'teams_stats.csv'
    
    if not matches_file.exists():
        print(f"   ⚠️  Fichier non trouvé: {matches_file}")
        print("   💡 Générez les données avec: python src/create_sample_data.py")
        return False
    
    if not teams_file.exists():
        print(f"   ⚠️  Fichier non trouvé: {teams_file}")
        print("   💡 Générez les données avec: python src/create_sample_data.py")
        return False
    
    try:
        matches_df = pd.read_csv(matches_file)
        teams_df = pd.read_csv(teams_file)
        print(f"   ✅ Données chargées: {len(matches_df)} matchs, {len(teams_df)} équipes")
    except Exception as e:
        print(f"   ❌ Erreur de chargement: {e}")
        return False
    
    # Test des opérations du notebook
    print("\n🔧 Test des opérations...")
    try:
        # Test basique
        result_counts = matches_df['result'].value_counts()
        numeric_cols = matches_df.select_dtypes(include=[np.number]).columns
        correlation_matrix = matches_df[numeric_cols].corr()
        
        # Test visualisation (sans afficher)
        import matplotlib
        matplotlib.use('Agg')
        fig, ax = plt.subplots(figsize=(6, 4))
        result_counts.plot(kind='bar', ax=ax)
        plt.close(fig)
        
        print("   ✅ Toutes les opérations fonctionnent")
    except Exception as e:
        print(f"   ❌ Erreur dans les opérations: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("✅ NOTEBOOK PRÊT À UTILISER!")
    print("=" * 60)
    print("\n📝 Pour ouvrir le notebook:")
    print("   jupyter notebook notebooks/01_EDA.ipynb")
    print("\n   Ou avec JupyterLab:")
    print("   jupyter lab notebooks/01_EDA.ipynb")
    print("\n💡 Astuce: Exécutez les cellules une par une (Shift+Enter)")
    
    return True


if __name__ == "__main__":
    success = test_notebook()
    sys.exit(0 if success else 1)

