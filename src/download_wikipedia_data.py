"""
Script pour télécharger des données CAN depuis Wikipedia
"""

import pandas as pd
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

DATA_PATH = Path('data/raw')
DATA_PATH.mkdir(parents=True, exist_ok=True)


def download_can_wikipedia_tables():
    """Télécharge les tableaux de la page Wikipedia CAN"""
    print("=" * 60)
    print("📚 Téléchargement des données Wikipedia - CAN")
    print("=" * 60)
    
    urls = {
        "CAN_general": "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations",
        "CAN_2025": "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations_2025",
        "CAN_history": "https://fr.wikipedia.org/wiki/Liste_des_finales_de_la_Coupe_d%27Afrique_des_nations"
    }
    
    all_tables = {}
    
    for name, url in urls.items():
        print(f"\n🔍 Analyse de: {name}")
        print(f"   URL: {url}")
        
        try:
            tables = pd.read_html(url)
            print(f"   ✅ {len(tables)} tableaux trouvés")
            
            # Sauvegarder chaque tableau
            for i, table in enumerate(tables):
                if len(table) > 0 and len(table.columns) > 1:
                    filename = DATA_PATH / f'wikipedia_{name}_table_{i+1}.csv'
                    table.to_csv(filename, index=False, encoding='utf-8')
                    print(f"      💾 Tableau {i+1}: {filename.name} ({table.shape[0]} lignes, {table.shape[1]} colonnes)")
                    all_tables[f"{name}_table_{i+1}"] = table
            
        except Exception as e:
            print(f"   ⚠️  Erreur: {e}")
            continue
    
    print("\n" + "=" * 60)
    print(f"✅ Téléchargement terminé!")
    print(f"   {len(all_tables)} tableaux sauvegardés dans: {DATA_PATH}")
    print("=" * 60)
    
    return all_tables


def preview_tables():
    """Affiche un aperçu des tableaux téléchargés"""
    print("\n📊 Aperçu des données téléchargées:\n")
    
    csv_files = list(DATA_PATH.glob('wikipedia_*.csv'))
    
    if not csv_files:
        print("   Aucun fichier trouvé")
        return
    
    for csv_file in csv_files[:5]:  # Afficher les 5 premiers
        try:
            df = pd.read_csv(csv_file)
            print(f"📄 {csv_file.name}")
            print(f"   Dimensions: {df.shape}")
            print(f"   Colonnes: {', '.join(df.columns[:5].tolist())}...")
            print(f"   Aperçu:")
            print(df.head(3).to_string())
            print("\n" + "-" * 60 + "\n")
        except Exception as e:
            print(f"   ⚠️  Erreur lecture {csv_file.name}: {e}\n")


if __name__ == "__main__":
    # Télécharger les données
    tables = download_can_wikipedia_tables()
    
    # Aperçu
    preview_tables()
    
    print("\n💡 Prochaines étapes:")
    print("   1. Examiner les fichiers dans data/raw/")
    print("   2. Identifier les données utiles pour votre projet")
    print("   3. Nettoyer et structurer les données")
    print("   4. Commencer l'EDA dans notebooks/01_EDA.ipynb")

