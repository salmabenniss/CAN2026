"""
Script pour convertir les fichiers Excel FootyStats en CSV
et les préparer pour l'analyse
"""

import pandas as pd
from pathlib import Path
import sys

DATA_PATH = Path('data/raw')
PROCESSED_PATH = Path('data/processed')
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def convert_excel_to_csv(excel_file: str, output_name: str = None):
    """
    Convertit un fichier Excel FootyStats en CSV
    
    Args:
        excel_file: Chemin vers le fichier Excel
        output_name: Nom du fichier CSV de sortie (optionnel)
    """
    excel_path = Path(excel_file)
    
    if not excel_path.exists():
        print(f"❌ Erreur: Le fichier {excel_file} n'existe pas")
        return None
    
    print(f"📖 Lecture du fichier: {excel_path.name}")
    
    try:
        # Lire le fichier Excel
        # Essayer de lire toutes les feuilles
        excel_file_obj = pd.ExcelFile(excel_path)
        print(f"   ✅ Fichier Excel valide")
        print(f"   📄 Feuilles trouvées: {excel_file_obj.sheet_names}")
        
        # Lire chaque feuille
        sheets_data = {}
        for sheet_name in excel_file_obj.sheet_names:
            print(f"\n   🔍 Lecture de la feuille: '{sheet_name}'")
            df = pd.read_excel(excel_path, sheet_name=sheet_name)
            sheets_data[sheet_name] = df
            print(f"      Dimensions: {df.shape[0]} lignes × {df.shape[1]} colonnes")
            print(f"      Colonnes: {', '.join(df.columns[:5].tolist())}...")
        
        # Sauvegarder chaque feuille en CSV
        saved_files = []
        for sheet_name, df in sheets_data.items():
            # Nom du fichier de sortie
            if output_name:
                base_name = output_name.replace('.csv', '')
            else:
                base_name = excel_path.stem
            
            # Nettoyer le nom de la feuille pour le nom de fichier
            clean_sheet_name = sheet_name.replace(' ', '_').replace('/', '_').lower()
            
            if len(sheets_data) > 1:
                csv_filename = f"{base_name}_{clean_sheet_name}.csv"
            else:
                csv_filename = f"{base_name}.csv"
            
            csv_path = DATA_PATH / csv_filename
            
            # Sauvegarder
            df.to_csv(csv_path, index=False, encoding='utf-8')
            saved_files.append(csv_path)
            print(f"      💾 Sauvegardé: {csv_path.name}")
        
        print(f"\n✅ Conversion terminée!")
        print(f"   {len(saved_files)} fichier(s) CSV créé(s) dans: {DATA_PATH}")
        
        return sheets_data
        
    except Exception as e:
        print(f"❌ Erreur lors de la conversion: {e}")
        return None


def analyze_footystats_structure(csv_file: str):
    """Analyse la structure d'un fichier CSV FootyStats"""
    csv_path = Path(csv_file)
    
    if not csv_path.exists():
        print(f"❌ Fichier non trouvé: {csv_file}")
        return
    
    print(f"\n📊 Analyse de: {csv_path.name}")
    print("=" * 60)
    
    df = pd.read_csv(csv_path)
    
    print(f"\n📐 Dimensions: {df.shape[0]} lignes × {df.shape[1]} colonnes")
    
    print(f"\n📋 Colonnes ({len(df.columns)}):")
    for i, col in enumerate(df.columns, 1):
        print(f"   {i:2d}. {col}")
    
    print(f"\n📈 Types de données:")
    print(df.dtypes)
    
    print(f"\n🔢 Statistiques descriptives:")
    print(df.describe())
    
    print(f"\n👀 Aperçu (5 premières lignes):")
    print(df.head())
    
    print(f"\n❓ Valeurs manquantes:")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("   Aucune valeur manquante!")
    
    # Suggestions
    print(f"\n💡 Suggestions:")
    if 'date' in df.columns.str.lower() or 'Date' in df.columns:
        print("   ✅ Colonne de date détectée - prêt pour l'analyse temporelle")
    if 'score' in df.columns.str.lower() or 'goals' in df.columns.str.lower():
        print("   ✅ Données de scores détectées - prêt pour la modélisation")
    if len(df) > 100:
        print(f"   ✅ Dataset suffisamment grand ({len(df)} lignes) pour l'analyse")


def main():
    """Fonction principale"""
    print("=" * 60)
    print("🔄 CONVERTISSEUR FOOTYSTATS EXCEL → CSV")
    print("=" * 60)
    
    if len(sys.argv) < 2:
        print("\n📝 Usage:")
        print("   python src/convert_footystats.py <fichier_excel>")
        print("\n   Exemple:")
        print("   python src/convert_footystats.py data/raw/can_2023.xlsx")
        print("\n   Ou pour analyser un CSV existant:")
        print("   python src/convert_footystats.py --analyze data/raw/matches.csv")
        print("\n💡 Astuce: Glissez-déposez le fichier Excel dans le terminal")
        return
    
    if sys.argv[1] == '--analyze' and len(sys.argv) > 2:
        # Mode analyse
        analyze_footystats_structure(sys.argv[2])
    else:
        # Mode conversion
        excel_file = sys.argv[1]
        convert_excel_to_csv(excel_file)
        
        # Proposer l'analyse
        print("\n" + "=" * 60)
        response = input("\n❓ Voulez-vous analyser le fichier converti? (o/n): ")
        if response.lower() in ['o', 'oui', 'y', 'yes']:
            # Trouver le dernier fichier créé
            csv_files = list(DATA_PATH.glob('*.csv'))
            if csv_files:
                latest = max(csv_files, key=lambda p: p.stat().st_mtime)
                analyze_footystats_structure(str(latest))


if __name__ == "__main__":
    main()

