# 🔄 Guide de Conversion FootyStats

## Utilisation du script de conversion

### Conversion d'un fichier Excel

```bash
python src/convert_footystats.py data/raw/votre_fichier.xlsx
```

Le script va:
1. ✅ Lire le fichier Excel
2. ✅ Détecter toutes les feuilles
3. ✅ Convertir chaque feuille en CSV
4. ✅ Sauvegarder dans `data/raw/`

### Analyser un fichier CSV

```bash
python src/convert_footystats.py --analyze data/raw/matches.csv
```

Cela affichera:
- Dimensions du dataset
- Liste des colonnes
- Types de données
- Statistiques descriptives
- Valeurs manquantes
- Suggestions

## Exemple complet

1. **Télécharger depuis FootyStats:**
   - Aller sur https://footystats.org/international/africa-cup-of-nations/datasets
   - Télécharger un fichier Excel (ex: `can_2023.xlsx`)

2. **Placer dans le projet:**
   ```bash
   # Glisser-déposer le fichier dans data/raw/
   # Ou utiliser la commande:
   cp ~/Downloads/can_2023.xlsx data/raw/
   ```

3. **Convertir:**
   ```bash
   python src/convert_footystats.py data/raw/can_2023.xlsx
   ```

4. **Analyser:**
   ```bash
   python src/convert_footystats.py --analyze data/raw/can_2023.csv
   ```

5. **Utiliser dans le notebook:**
   - Ouvrir `notebooks/01_EDA.ipynb`
   - Modifier le chemin si nécessaire
   - Exécuter les cellules!

## Astuces

- Le script gère automatiquement plusieurs feuilles Excel
- Les noms de fichiers sont nettoyés automatiquement
- Vous pouvez convertir plusieurs fichiers à la suite
- Les fichiers CSV sont sauvegardés avec l'encodage UTF-8

