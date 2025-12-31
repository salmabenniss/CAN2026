"""
Script pour récupérer des données ouvertes sur le football africain
Sources trouvées:
- FootyStats (datasets CAN)
- Sportmonks API
- CAF Official Website
- Wikipedia
"""

import pandas as pd
import requests
from pathlib import Path
import json

DATA_PATH = Path('data/raw')
DATA_PATH.mkdir(parents=True, exist_ok=True)


def fetch_footystats_info():
    """Informations sur FootyStats - datasets CAN"""
    print("=" * 60)
    print("📊 FootyStats - Datasets CAN")
    print("=" * 60)
    print("\n🔗 URL: https://footystats.org/international/africa-cup-of-nations/datasets")
    print("\n✅ Avantages:")
    print("   - Datasets Excel téléchargeables directement")
    print("   - Statistiques de matchs CAN")
    print("   - Données historiques")
    print("   - Gratuit")
    print("\n📥 Comment télécharger:")
    print("   1. Aller sur le site")
    print("   2. Choisir la saison/édition")
    print("   3. Télécharger le fichier Excel")
    print("   4. Convertir en CSV si nécessaire")


def fetch_wikipedia_can():
    """Récupère des données depuis Wikipedia"""
    print("\n" + "=" * 60)
    print("📚 Wikipedia - Données CAN")
    print("=" * 60)
    
    try:
        # Essayer de récupérer les tableaux depuis Wikipedia
        url = "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations"
        print(f"\n🔗 URL: {url}")
        print("\n📥 Téléchargement des tableaux...")
        
        tables = pd.read_html(url)
        print(f"✅ {len(tables)} tableaux trouvés sur Wikipedia")
        
        # Sauvegarder les tableaux intéressants
        for i, table in enumerate(tables):
            if len(table) > 0:
                filename = DATA_PATH / f'wikipedia_can_table_{i+1}.csv'
                table.to_csv(filename, index=False)
                print(f"   💾 Tableau {i+1} sauvegardé: {filename.name}")
                print(f"      Dimensions: {table.shape}")
        
        return tables
    except Exception as e:
        print(f"⚠️  Erreur lors du téléchargement: {e}")
        print("   Vous pouvez toujours copier-coller les tableaux manuellement")
        return None


def create_data_sources_summary():
    """Crée un résumé des sources de données"""
    sources = {
        "FootyStats": {
            "url": "https://footystats.org/international/africa-cup-of-nations/datasets",
            "type": "Excel/CSV téléchargeable",
            "données": "Matchs, statistiques, classements CAN",
            "gratuit": True,
            "difficulté": "Facile"
        },
        "Wikipedia": {
            "url": "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations",
            "type": "Scraping HTML",
            "données": "Historique, palmarès, statistiques",
            "gratuit": True,
            "difficulté": "Facile"
        },
        "CAF Official": {
            "url": "https://www.cafonline.com/afcon2025/",
            "type": "Site web officiel",
            "données": "Calendrier, équipes, résultats officiels",
            "gratuit": True,
            "difficulté": "Moyen (scraping)"
        },
        "Sportmonks API": {
            "url": "https://www.sportmonks.com/football-api/",
            "type": "API REST",
            "données": "Statistiques détaillées, temps réel",
            "gratuit": "Version limitée",
            "difficulté": "Moyen"
        },
        "Kaggle": {
            "url": "https://www.kaggle.com/datasets?search=african+cup+of+nations",
            "type": "Datasets",
            "données": "Varié selon le dataset",
            "gratuit": True,
            "difficulté": "Facile"
        }
    }
    
    summary = "\n" + "=" * 60 + "\n"
    summary += "📋 RÉSUMÉ DES SOURCES DE DONNÉES\n"
    summary += "=" * 60 + "\n\n"
    
    for name, info in sources.items():
        summary += f"🔹 {name}\n"
        summary += f"   URL: {info['url']}\n"
        summary += f"   Type: {info['type']}\n"
        summary += f"   Données: {info['données']}\n"
        summary += f"   Gratuit: {info['gratuit']}\n"
        summary += f"   Difficulté: {info['difficulté']}\n\n"
    
    # Sauvegarder
    with open('DATA_SOURCES.md', 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(summary)
    print("✅ Résumé sauvegardé dans DATA_SOURCES.md")


def main():
    """Fonction principale"""
    print("\n" + "=" * 60)
    print("🔍 RECHERCHE DE DONNÉES OUVERTES - CAN 2025")
    print("=" * 60)
    
    # 1. FootyStats
    fetch_footystats_info()
    
    # 2. Wikipedia
    print("\n")
    tables = fetch_wikipedia_can()
    
    # 3. Résumé des sources
    create_data_sources_summary()
    
    print("\n" + "=" * 60)
    print("✅ Recherche terminée!")
    print("=" * 60)
    print("\n💡 Recommandation:")
    print("   Commencez par FootyStats (le plus simple)")
    print("   Puis complétez avec Wikipedia pour l'historique")
    print("\n📁 Les données téléchargées sont dans: data/raw/")


if __name__ == "__main__":
    main()

