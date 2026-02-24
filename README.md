# Automated Market Intelligence
### Veille Concurrentielle & Dynamic Pricing — Simulation e-commerce Beauté
> *Bachelor Business & Data | Projet 3/3 — Data Engineering & Market Analysis*


---
![Aperçu du Dashboard](assets/dashboard.png)
<p align="center"><img src="assets/dashboard.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard2.png)
<p align="center"><img src="assets/dashboard2.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard3.png)
<p align="center"><img src="assets/dashboard3.png" width="800"></p>
---
## Objectif Business

Dans un marché e-commerce ultra-compétitif (Sephora, L'Oréal, Nocibé…), **réagir en temps réel aux promotions concurrentes** est un avantage stratégique décisif.  
Ce projet simule un système de **veille tarifaire automatisée** capable de :
- Collecter les prix concurrents (scraping simulé, éthique et RGPD-conforme)
- Déclencher des **alertes Dynamic Pricing** dès qu'un écart critique est détecté
- Produire un rapport visuel interactif pour les équipes Marketing & Pricing

---

## Stack Technique

| Outil | Usage |
|-------|-------|
| `Python 3.x` | Logique de simulation & traitement des données |
| `random` | Génération de données de marché réalistes |
| `json` | Sérialisation des données pour l'export |
| `Chart.js` | Graphiques interactifs dans le rapport HTML |
| `HTML/CSS` | Dashboard de visualisation professionnel |

---

## Structure du projet

```
market-intelligence/
│
├── Scraper_Simulator.py   # Script principal (collecte + analyse + export)
├── price_analysis.html    # Dashboard interactif généré automatiquement
└── README.md              # Documentation du projet
```

---

## Fonctionnement du Script

### 1. Simulation du Scraping
Le script `Scraper_Simulator.py` simule la collecte de données depuis un site e-commerce concurrent.  
Dans un contexte de production réel, cette étape utiliserait des librairies comme `BeautifulSoup` ou `Scrapy` pour extraire les prix en temps réel, dans le respect des CGU du site cible.

**50 produits** sont générés sur **5 catégories** :
- Soin Visage · Maquillage · Parfum · Soin Corps · Cheveux

### 2. Règle d'Alerte — Dynamic Pricing
```python
# Règle logique centrale
if gap_pct > 10:  # Notre prix est +10% plus cher que le concurrent
    trigger_alert(product)
    recommend_price_cut(competitor_price * 0.99)
```
Dès qu'un produit dépasse ce seuil, le système recommande automatiquement un **prix d'ajustement** à -1% sous le concurrent pour rester compétitif.

### 3. Analyse par Catégorie
Le script calcule les **prix moyens** par catégorie (concurrent vs nous) et génère un **graphique à barres comparatif** directement intégré dans le rapport HTML.

---

## Lancement

```bash
# Installation (aucune dépendance externe requise)
python Scraper_Simulator.py

# Le rapport est généré automatiquement :
# -> price_analysis.html
```

---

## Stratégie Dynamic Pricing

Le **Dynamic Pricing** (tarification dynamique) consiste à ajuster les prix en temps réel selon :

| Signal | Réaction Pricing |
|--------|-----------------|
| Concurrent -10% moins cher | Réduction du prix (-1% sous concurrent) |
| Concurrent +5% plus cher | Maintien du prix (marge préservée) |
| Rupture de stock concurrent | Opportunité d'augmenter le prix (+5%) |
| Période promotionnelle (Soldes, BF) | Alignement tarifaire automatique |

Ce flux de données constitue la **base d'entrée** d'un moteur de pricing stratégique.

---

## IA-Ready : L'étape suivante

Ce projet est conçu pour évoluer vers une **solution IA complète** :

```
Scraping -> Collecte données -> [CE PROJET]
     |
Nettoyage & Feature Engineering (Pandas, NumPy)
     |
Modèle ML de prédiction de prix optimal (scikit-learn / XGBoost)
     |
API REST d'ajustement automatique des prix (FastAPI)
     |
Dashboard temps réel (Streamlit / PowerBI)
```

Un algorithme de **Reinforcement Learning** pourrait par exemple apprendre à optimiser la marge globale tout en restant compétitif — sans intervention humaine.

---

## Résultats types

```
50 produits analysés
3 alertes Dynamic Pricing déclenchées
Prix moyens : Concurrent 42.09€ | Nous 40.66€
Recommandation : Réduire 3 tarifs pour maximiser la compétitivité
```

---

## Valeur Business

> *"Ce système permettrait à une équipe e-commerce de réduire son délai de réaction face aux promotions concurrentes de **48h à moins de 15 minutes**, augmentant mécaniquement le taux de conversion sur les catégories sous pression prix."*

**ROI estimé** : Sur un catalogue de 500 produits, un réajustement automatique sur 10% des références peut représenter **+3 à 8% de chiffre d'affaires additionnel** lors des périodes promotionnelles.

---

---

*Note éthique : Ce projet simule le scraping pour des raisons pédagogiques. Tout scraping réel doit respecter les CGU des sites cibles, le fichier `robots.txt` et la réglementation RGPD.*
