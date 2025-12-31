# 🚀 Guide Rapide - Récupération de Données

## ✅ Option 1: FootyStats (RECOMMANDÉ - Le plus simple!)

### Pourquoi FootyStats?
- ✅ **Gratuit et direct** - Pas besoin d'API
- ✅ **Données prêtes** - Format Excel/CSV
- ✅ **Statistiques complètes** - Matchs, buts, tirs, possession, etc.
- ✅ **Historique** - Plusieurs éditions disponibles

### Comment faire (5 minutes):

1. **Aller sur le site:**
   ```
   https://footystats.org/international/africa-cup-of-nations/datasets
   ```

2. **Télécharger les datasets:**
   - Choisir une édition (ex: CAN 2023, CAN 2021)
   - Cliquer sur "Download Dataset" (format Excel)
   - Télécharger plusieurs éditions si possible

3. **Convertir en CSV:**
   ```python
   import pandas as pd
   
   # Lire le fichier Excel
   df = pd.read_excel('data/raw/footystats_can_2023.xlsx')
   
   # Explorer
   print(df.head())
   print(df.columns)
   
   # Sauvegarder en CSV
   df.to_csv('data/raw/matches.csv', index=False)
   ```

4. **Placer dans le projet:**
   - Mettre les fichiers dans `data/raw/`
   - Renommer clairement (ex: `matches_can_2023.csv`)

---

## ✅ Option 2: Wikipedia (Manuel - 10 minutes)

Wikipedia bloque les scripts automatiques, mais vous pouvez:

1. **Aller sur:**
   ```
   https://fr.wikipedia.org/wiki/Coupe_d%27Afrique_des_nations
   ```

2. **Copier les tableaux intéressants:**
   - Tableau des éditions (années, gagnants, etc.)
   - Statistiques historiques
   - Classements

3. **Coller dans Excel/LibreOffice:**
   - Copier-coller le tableau
   - Sauvegarder en CSV
   - Placer dans `data/raw/`

---

## ✅ Option 3: Utiliser les données d'exemple (Pour commencer)

Si vous voulez commencer immédiatement l'analyse:

```bash
python src/create_sample_data.py
```

Cela génère:
- `data/raw/matches.csv` - 200 matchs simulés
- `data/raw/teams_stats.csv` - Statistiques de 26 équipes

**Avantage:** Vous pouvez commencer l'EDA tout de suite, puis remplacer par de vraies données plus tard.

---

## 📋 Checklist de Données Nécessaires

Pour votre projet, vous avez besoin de:

- [ ] **Résultats de matchs**
  - Équipe 1, Équipe 2
  - Score (buts équipe 1, buts équipe 2)
  - Date
  - Résultat (Victoire/Nul/Défaite)

- [ ] **Statistiques de matchs** (si disponibles)
  - Possession (%)
  - Tirs (totaux, cadrés)
  - Corners
  - Fautes, cartons

- [ ] **Statistiques d'équipes** (optionnel mais utile)
  - Classement FIFA
  - Historique de performances
  - Taux de victoire

---

## 🎯 Plan d'Action Recommandé

### Aujourd'hui (30 min):
1. ✅ Aller sur FootyStats
2. ✅ Télécharger 1-2 datasets CAN
3. ✅ Convertir en CSV
4. ✅ Placer dans `data/raw/`

### Demain:
1. Commencer l'EDA avec ces données
2. Si besoin, compléter avec Wikipedia (manuel)
3. Nettoyer et structurer les données

---

## 💡 Astuce

**Vous pouvez combiner les approches:**
- Commencez avec les données d'exemple pour développer votre code
- Remplacez progressivement par de vraies données de FootyStats
- Complétez avec des données historiques de Wikipedia

---

## ❓ Besoin d'aide?

Si vous avez des difficultés:
1. Utilisez `python src/create_sample_data.py` pour commencer
2. Pendant ce temps, téléchargez les vraies données de FootyStats
3. Remplacez les données d'exemple quand vous êtes prêt

**L'important est de commencer l'analyse!** Vous pouvez toujours améliorer les données ensuite.

