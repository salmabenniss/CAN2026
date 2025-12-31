# Sources de Données Ouvertes - CAN 2025

## 🎯 Sources Recommandées (par ordre de facilité)

### 1. 📊 FootyStats - **RECOMMANDÉ EN PREMIER**
- **URL**: https://footystats.org/international/africa-cup-of-nations/datasets
- **Type**: Fichiers Excel/CSV téléchargeables directement
- **Données**: 
  - Résultats de matchs CAN
  - Statistiques détaillées (buts, tirs, possession, etc.)
  - Classements par groupe
  - Historique des éditions
- **Avantages**: 
  - ✅ Gratuit
  - ✅ Données prêtes à l'emploi
  - ✅ Pas besoin d'API
  - ✅ Format structuré
- **Comment utiliser**:
  1. Aller sur le site
  2. Choisir l'édition CAN souhaitée
  3. Télécharger le fichier Excel
  4. Convertir en CSV: `pandas.read_excel()` ou Excel → Save as CSV
  5. Placer dans `data/raw/`

### 2. 📚 Wikipedia
- **URL**: https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations
- **Type**: Scraping HTML (ou copier-coller manuel)
- **Données**:
  - Historique complet de la CAN
  - Palmarès par édition
  - Statistiques générales
  - Liste des équipes participantes
- **Avantages**:
  - ✅ Gratuit
  - ✅ Données historiques complètes
  - ✅ Facile à extraire avec pandas
- **Comment utiliser**:
  ```python
  import pandas as pd
  url = "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations"
  tables = pd.read_html(url)
  # tables contient tous les tableaux de la page
  ```

### 3. 🌐 CAF Official Website
- **URL**: https://www.cafonline.com/afcon2025/
- **Type**: Site web officiel (scraping nécessaire)
- **Données**:
  - Calendrier officiel CAN 2025
  - Équipes qualifiées
  - Résultats en temps réel (pendant le tournoi)
  - Statistiques officielles
- **Avantages**:
  - ✅ Source officielle
  - ✅ Données à jour
- **Inconvénients**:
  - ⚠️ Nécessite du scraping
  - ⚠️ Structure peut changer

### 4. 🔌 Sportmonks API
- **URL**: https://www.sportmonks.com/football-api/
- **Type**: API REST
- **Données**:
  - Statistiques détaillées de matchs
  - Données en temps réel
  - Historique
- **Avantages**:
  - ✅ Données structurées
  - ✅ Mises à jour automatiques
- **Inconvénients**:
  - ⚠️ Version gratuite limitée
  - ⚠️ Nécessite une clé API
  - ⚠️ Rate limiting

### 5. 📦 Kaggle Datasets
- **URL**: https://www.kaggle.com/datasets?search=african+cup+of+nations
- **Type**: Datasets prêts à l'emploi
- **Datasets recommandés**:
  - "International Football Results" - Résultats de matchs internationaux
  - "African Cup of Nations" - Données spécifiques CAN
  - "World Football Database" - Base complète
- **Avantages**:
  - ✅ Datasets variés
  - ✅ Souvent déjà nettoyés
  - ✅ Documentation incluse
- **Comment utiliser**:
  ```bash
  pip install kaggle
  kaggle datasets download -d <dataset-name>
  ```

## 🚀 Plan d'Action Recommandé

### Étape 1: FootyStats (30 min)
1. Aller sur https://footystats.org/international/africa-cup-of-nations/datasets
2. Télécharger les datasets des dernières éditions CAN
3. Convertir en CSV et placer dans `data/raw/`
4. Examiner la structure des données

### Étape 2: Wikipedia (20 min)
1. Utiliser le script `src/fetch_open_data.py`
2. Ou extraire manuellement les tableaux intéressants
3. Compléter avec des données historiques

### Étape 3: Compléter si nécessaire (optionnel)
- Kaggle pour des datasets supplémentaires
- APIs pour des données en temps réel (si besoin)

## 📝 Structure des Données Nécessaires

Pour votre projet, vous avez besoin de:

- [x] **Résultats de matchs**
  - Équipes (équipe 1, équipe 2)
  - Scores (buts équipe 1, buts équipe 2)
  - Date du match
  - Compétition (CAN 2025 ou historique)

- [x] **Statistiques de matchs** (si disponibles)
  - Possession (%)
  - Tirs (totaux, cadrés)
  - Corners
  - Fautes, cartons
  - Autres métriques

- [x] **Statistiques d'équipes**
  - Classement FIFA
  - Historique de performances
  - Statistiques agrégées

## 🔧 Scripts Utiles

### Télécharger depuis Wikipedia
```python
import pandas as pd
from pathlib import Path

url = "https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations"
tables = pd.read_html(url)

# Sauvegarder les tableaux intéressants
for i, table in enumerate(tables):
    if len(table) > 5:  # Filtrer les petits tableaux
        table.to_csv(f'data/raw/wikipedia_table_{i}.csv', index=False)
```

### Lire un fichier Excel de FootyStats
```python
import pandas as pd

# Lire le fichier Excel
df = pd.read_excel('data/raw/footystats_can.xlsx')

# Explorer
print(df.head())
print(df.info())
print(df.describe())

# Sauvegarder en CSV
df.to_csv('data/raw/matches.csv', index=False)
```

## ⚠️ Notes Importantes

1. **Respectez les conditions d'utilisation** de chaque source
2. **Sauvegardez toujours** les données brutes dans `data/raw/`
3. **Documentez** la source de chaque fichier
4. **Vérifiez la qualité** des données (valeurs manquantes, incohérences)
5. **Créez des backups** des données importantes

## 📧 Besoin d'aide?

Si vous avez des difficultés à récupérer les données:
1. Utilisez d'abord les données d'exemple: `python src/create_sample_data.py`
2. Commencez l'analyse avec ces données
3. Remplacez progressivement par des données réelles
