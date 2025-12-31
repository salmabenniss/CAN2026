# 🚀 Guide de Démarrage Rapide

## ✅ Vérification rapide

Avant de commencer, vérifiez que tout fonctionne:

```bash
python3 test_notebook.py
```

## 📓 Ouvrir le notebook EDA

### Option 1: Jupyter Notebook (classique)
```bash
jupyter notebook notebooks/01_EDA.ipynb
```

### Option 2: JupyterLab (moderne)
```bash
jupyter lab notebooks/01_EDA.ipynb
```

### Option 3: VS Code
- Ouvrir le fichier `notebooks/01_EDA.ipynb`
- VS Code l'ouvrira automatiquement comme notebook

## 🎯 Utilisation du notebook

1. **Exécuter les cellules une par une:**
   - `Shift + Enter` : Exécuter la cellule et passer à la suivante
   - `Ctrl + Enter` : Exécuter la cellule sans avancer

2. **Ordre recommandé:**
   - Commencez par la première cellule (imports)
   - Puis chargez les données
   - Exécutez les analyses dans l'ordre

3. **Si une erreur survient:**
   - Vérifiez que les données sont dans `data/raw/`
   - Relancez `python src/create_sample_data.py` si besoin
   - Vérifiez les imports: `pip install -r requirements.txt`

## 📊 Données disponibles

Actuellement dans `data/raw/`:
- ✅ `matches.csv` - 200 matchs avec statistiques complètes
- ✅ `teams_stats.csv` - Statistiques de 26 équipes

## 🔄 Remplacer par de vraies données

Quand vous aurez téléchargé des données FootyStats:

1. **Convertir l'Excel:**
   ```bash
   python src/convert_footystats.py data/raw/votre_fichier.xlsx
   ```

2. **Modifier le notebook si nécessaire:**
   - Les noms de colonnes peuvent varier
   - Adaptez les noms dans les cellules du notebook

## 💡 Prochaines étapes après l'EDA

1. **Feature Engineering** (notebook 02)
   - Créer de nouvelles variables
   - Préparer les données pour la modélisation

2. **Modélisation** (notebook 03)
   - Entraîner des modèles prédictifs
   - Évaluer les performances

3. **Visualisations finales** (notebook 04)
   - Créer des graphiques pour la présentation
   - Préparer les résultats

## ❓ Problèmes courants

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "FileNotFoundError: matches.csv"
```bash
python src/create_sample_data.py
```

### "Seaborn style not found"
- Le notebook utilise un fallback automatique
- Ou installez une version récente: `pip install --upgrade seaborn`

### Jupyter ne démarre pas
```bash
pip install jupyter
jupyter --version
```

## 📞 Besoin d'aide?

- Consultez `README.md` pour la documentation complète
- Voir `DATA_SOURCES.md` pour les sources de données
- Voir `PROJECT_PLAN.md` pour le plan du projet

