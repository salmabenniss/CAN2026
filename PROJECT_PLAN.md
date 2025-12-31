# Plan de Projet - CAN 2025 Analytics

## 📅 Timeline

### Semaine 1 (Maintenant - ~20 déc)
- [x] Setup du projet
- [ ] Collecte des données (open data, APIs, simulation)
- [ ] EDA initiale

### Semaine 2 (~21-27 déc)
- [ ] Feature engineering
- [ ] Modélisation initiale
- [ ] Premiers résultats

### Semaine 3 (~28 déc - 3 jan)
- [ ] Finalisation des modèles
- [ ] Visualisations finales
- [ ] Documentation

### Semaine 4 (4 jan)
- [ ] Préparation de la présentation
- [ ] Vidéo de démonstration
- [ ] **SOUMISSION: 4 janvier 23h59**

## 📊 Sources de données possibles

### Open Data
1. **Football-Data.org** - API gratuite pour données de matchs
2. **Kaggle** - Datasets sur le football africain
3. **Wikipedia** - Données historiques CAN
4. **FIFA/CAF** - Statistiques officielles (si disponibles)

### Données simulées
- Créer un dataset réaliste basé sur:
  - Historique des éditions précédentes
  - Statistiques moyennes des équipes africaines
  - Patterns de matchs typiques

## 🎯 Étapes du projet

### 1. Collecte et préparation des données
- Identifier les sources
- Extraire/charger les données
- Nettoyer et structurer
- Créer un dataset unifié

### 2. Analyse Exploratoire (EDA)
- Statistiques descriptives
- Distributions des variables
- Corrélations
- Identification des patterns
- Visualisations clés

### 3. Feature Engineering
- Création de features pertinentes:
  - Forme récente des équipes
  - Statistiques historiques
  - Indicateurs de performance
  - Features dérivées (ratios, moyennes glissantes)

### 4. Modélisation
- Modèles à tester:
  - Régression logistique
  - Random Forest
  - Gradient Boosting
  - (Optionnel) XGBoost, LightGBM
- Validation croisée
- Sélection du meilleur modèle

### 5. Analyse des résultats
- Interprétation métier
- Importance des features
- Visualisations des prédictions
- Cas d'usage concrets

### 6. Présentation
- Slides structurées:
  1. Contexte et objectifs
  2. Données et méthodologie
  3. Résultats clés
  4. Modélisation et prédictions
  5. Conclusion et valeur ajoutée
- Vidéo de démonstration (5-10 min)

## 💡 Points d'innovation possibles

1. **Features créatives**: 
   - Analyse de la forme récente (derniers 5 matchs)
   - Facteur "momentum" (série de victoires/défaites)
   - Indicateurs de cohésion d'équipe

2. **Visualisations innovantes**:
   - Dashboard interactif avec Plotly
   - Cartes de chaleur des performances
   - Graphiques de probabilités de victoire

3. **Approche méthodologique**:
   - Validation temporelle (train sur anciennes éditions, test sur récentes)
   - Analyse de sensibilité
   - Scénarios "what-if"

## ✅ Checklist finale

- [ ] Code propre et commenté
- [ ] Notebooks bien structurés et documentés
- [ ] Modèle sauvegardé et reproductible
- [ ] Visualisations claires et pertinentes
- [ ] Présentation professionnelle (15-20 slides)
- [ ] Vidéo de démonstration (5-10 min)
- [ ] README complet
- [ ] Documentation de la méthodologie
- [ ] Tous les fichiers accessibles (GitHub/Drive)

