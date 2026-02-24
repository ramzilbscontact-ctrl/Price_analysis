"""
========================================================
  Automated Market Intelligence - Scraper Simulator
  Bachelor Business & Data | Dynamic Pricing Project
  Simule la collecte de prix concurrents (Sephora/L'Oréal)
========================================================
"""

import random
import json
from datetime import datetime

# ── 1. SIMULATION DES DONNÉES ────────────────────────────────────────────────

random.seed(42)

CATEGORIES = {
    "Soin Visage":     (18.0, 85.0),
    "Maquillage":      (12.0, 55.0),
    "Parfum":          (35.0, 120.0),
    "Soin Corps":      (10.0, 45.0),
    "Cheveux":         (8.0,  40.0),
}

PRODUCT_NAMES = {
    "Soin Visage":  ["Crème Hydratante SPF30", "Sérum Vitamine C", "Masque Purifiant",
                     "Contour des Yeux", "Fluide Anti-Âge", "Essence Éclat",
                     "Crème Nuit Régénérante", "Baume Lèvres Nourrissant",
                     "Gel Nettoyant Doux", "Lotion Tonique Rose"],
    "Maquillage":   ["Foundation Longue Tenue", "Rouge à Lèvres Velvet", "Mascara Volume",
                     "Palette Yeux Smoky", "Highlighter Poudre", "Blush Pêche",
                     "Liner Waterproof", "BB Cream SPF20", "Correcteur HD", "Poudre Libre"],
    "Parfum":       ["Eau de Parfum Floral", "Cologne Boisée 100ml", "Brume Corps Vanille",
                     "Parfum Intense 50ml", "Roll-On Musc", "Coffret Miniatures",
                     "Eau Fraîche Agrumes", "Parfum Nuit Orientale", "Solid Perfume Rose",
                     "Eau de Toilette Sport"],
    "Soin Corps":   ["Lait Corps Karité", "Gommage Sucre", "Huile Sèche Éclat",
                     "Crème Mains Intense", "Beurre Corps Cacao", "Sérum Anti-Cellulite",
                     "Crème Pieds Réparatrice", "Lotion Auto-Bronzante", "Gel Douche Aloe",
                     "Bain Moussant Relaxant"],
    "Cheveux":      ["Shampooing Kératine", "Masque Nutrition Intense", "Huile Argan",
                     "Après-Shampooing Lissant", "Spray Thermoprotecteur", "Sérum Anti-Frisottis",
                     "Shampooing Sec", "Crème Coiffante", "Traitement Color-Protect",
                     "Ampuoles Chute Cheveux"],
}

def simulate_scraping():
    """Simule la collecte de données depuis un site e-commerce concurrent."""
    products = []
    pid = 1

    for category, (price_min, price_max) in CATEGORIES.items():
        names = PRODUCT_NAMES[category]
        for name in names:
            competitor_price = round(random.uniform(price_min, price_max), 2)
            # Notre prix : légèrement différent (±15%)
            variation = random.uniform(-0.15, 0.12)
            our_price = round(competitor_price * (1 + variation), 2)
            gap_pct = round((our_price - competitor_price) / competitor_price * 100, 2)

            products.append({
                "id":               pid,
                "category":         category,
                "product":          name,
                "competitor_price": competitor_price,
                "our_price":        our_price,
                "gap_pct":          gap_pct,
                "alert":            gap_pct > 10,   # concurrent +10% moins cher
            })
            pid += 1

    return products

# ── 2. RÈGLE D'ALERTE ────────────────────────────────────────────────────────

def check_alerts(products):
    """Si le concurrent est ≥10% moins cher → alerte Dynamic Pricing."""
    alerts = [p for p in products if p["alert"]]
    print(f"\n{'='*60}")
    print(f"  ALERTES DYNAMIC PRICING  ({len(alerts)} produit(s))")
    print(f"{'='*60}")
    for p in alerts:
        print(f"  [{p['category']}] {p['product']}")
        print(f"     Concurrent : {p['competitor_price']}€  |  Nous : {p['our_price']}€  |  Écart : +{p['gap_pct']}%")
        print(f"     → ACTION : Réduire notre prix à {round(p['competitor_price']*0.99,2)}€ (-1% vs concurrent)\n")
    return alerts

# ── 3. STATISTIQUES PAR CATÉGORIE ────────────────────────────────────────────

def category_stats(products):
    stats = {}
    for p in products:
        cat = p["category"]
        if cat not in stats:
            stats[cat] = {"competitor": [], "ours": []}
        stats[cat]["competitor"].append(p["competitor_price"])
        stats[cat]["ours"].append(p["our_price"])

    result = {}
    for cat, v in stats.items():
        result[cat] = {
            "avg_competitor": round(sum(v["competitor"]) / len(v["competitor"]), 2),
            "avg_ours":       round(sum(v["ours"]) / len(v["ours"]), 2),
        }
    return result

# ── 4. EXPORT HTML ──────────────────────────────────────────────────────────

def generate_html(products, stats, alerts):
    now = datetime.now().strftime("%d/%m/%Y %H:%M")

    # Données pour Chart.js
    labels    = list(stats.keys())
    comp_vals = [stats[c]["avg_competitor"] for c in labels]
    our_vals  = [stats[c]["avg_ours"]       for c in labels]

    # Lignes du tableau
    rows = ""
    for p in products:
        gap_color = "#e74c3c" if p["gap_pct"] > 10 else ("#27ae60" if p["gap_pct"] < -5 else "#f39c12")
        alert_badge = '<span class="badge alert-badge">ALERTE</span>' if p["alert"] else ""
        rows += f"""
        <tr>
            <td>{p['id']}</td>
            <td><span class="cat-badge">{p['category']}</span></td>
            <td>{p['product']}</td>
            <td class="price">{p['competitor_price']:.2f} €</td>
            <td class="price">{p['our_price']:.2f} €</td>
            <td style="color:{gap_color};font-weight:700;">{p['gap_pct']:+.2f}% {alert_badge}</td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Automated Market Intelligence | Dynamic Pricing</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.0/chart.umd.min.js"></script>
<style>
  :root {{
    --primary: #1a1a2e;
    --accent:  #e94560;
    --gold:    #f5a623;
    --light:   #f8f9fa;
    --card:    #ffffff;
  }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:'Segoe UI',Arial,sans-serif; background:#0f0f1a; color:#e0e0e0; }}

  /* HEADER */
  .header {{
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    padding: 40px 60px;
    border-bottom: 3px solid var(--accent);
  }}
  .header h1 {{ font-size:2.4rem; color:#fff; letter-spacing:2px; }}
  .header h1 span {{ color: var(--accent); }}
  .header p {{ color:#aaa; margin-top:8px; font-size:1rem; }}
  .header .meta {{ margin-top:16px; display:flex; gap:20px; flex-wrap:wrap; }}
  .header .meta span {{
    background:rgba(255,255,255,0.08); padding:6px 14px; border-radius:20px;
    font-size:.82rem; color:#ccc;
  }}

  /* KPI CARDS */
  .kpi-grid {{
    display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
    gap:20px; padding:40px 60px 20px;
  }}
  .kpi {{
    background:#1e1e30; border-radius:12px; padding:24px;
    border-left:4px solid var(--accent); text-align:center;
  }}
  .kpi .value {{ font-size:2rem; font-weight:700; color:var(--accent); }}
  .kpi .label {{ font-size:.85rem; color:#888; margin-top:6px; }}

  /* CHART */
  .chart-section {{
    margin: 0 60px 40px;
    background:#1e1e30; border-radius:16px; padding:30px;
  }}
  .chart-section h2 {{ color:#fff; margin-bottom:20px; font-size:1.3rem; }}
  .chart-section canvas {{ max-height:320px; }}

  /* TABLE */
  .table-section {{ padding: 0 60px 60px; }}
  .table-section h2 {{ color:#fff; margin-bottom:16px; font-size:1.3rem; }}
  .table-wrap {{ overflow-x:auto; border-radius:12px; }}
  table {{ width:100%; border-collapse:collapse; background:#1e1e30; }}
  th {{
    background:#16213e; color:#aaa; font-size:.78rem; letter-spacing:1px;
    text-transform:uppercase; padding:14px 16px; text-align:left;
  }}
  td {{ padding:12px 16px; border-bottom:1px solid #2a2a40; font-size:.88rem; }}
  tr:hover td {{ background:#252540; }}
  .price {{ font-weight:600; }}
  .cat-badge {{
    background:#0f3460; color:#7ec8e3; padding:3px 10px;
    border-radius:12px; font-size:.75rem;
  }}
  .badge {{ padding:2px 8px; border-radius:10px; font-size:.72rem; margin-left:6px; }}
  .alert-badge {{ background:#e94560; color:#fff; }}

  /* FOOTER */
  footer {{
    text-align:center; padding:24px; color:#555; font-size:.8rem;
    border-top:1px solid #2a2a40;
  }}
</style>
</head>
<body>

<div class="header">
  <h1>Automated <span>Market Intelligence</span></h1>
  <p>Système de veille concurrentielle & Dynamic Pricing — Simulation e-commerce Beauté</p>
  <div class="meta">
    <span>Généré le {now}</span>
    <span>Source simulée : Sephora / L'Oréal</span>
    <span>{len(products)} produits analysés</span>
    <span>{len(alerts)} alertes actives</span>
  </div>
</div>

<div class="kpi-grid">
  <div class="kpi">
    <div class="value">{len(products)}</div>
    <div class="label">Produits surveillés</div>
  </div>
  <div class="kpi">
    <div class="value" style="color:#e74c3c;">{len(alerts)}</div>
    <div class="label">Alertes Prix (>+10%)</div>
  </div>
  <div class="kpi">
    <div class="value" style="color:#27ae60;">{len([p for p in products if p['gap_pct'] < 0])}</div>
    <div class="label">Produits compétitifs</div>
  </div>
  <div class="kpi">
    <div class="value" style="color:#f5a623;">
      {round(sum(p['competitor_price'] for p in products)/len(products),2)}€
    </div>
    <div class="label">Prix moyen concurrent</div>
  </div>
  <div class="kpi">
    <div class="value">
      {round(sum(p['our_price'] for p in products)/len(products),2)}€
    </div>
    <div class="label">Notre prix moyen</div>
  </div>
</div>

<div class="chart-section">
  <h2>Prix moyens par catégorie — Concurrent vs Nous</h2>
  <canvas id="barChart"></canvas>
</div>

<div class="table-section">
  <h2>Tableau comparatif des 50 produits</h2>
  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th>#</th><th>Catégorie</th><th>Produit</th>
          <th>Prix Concurrent</th><th>Notre Prix</th><th>Écart %</th>
        </tr>
      </thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
</div>

<footer>
  Bachelor Business &amp; Data · Automated Market Intelligence · Dynamic Pricing Simulation
</footer>

<script>
const ctx = document.getElementById('barChart').getContext('2d');
new Chart(ctx, {{
  type: 'bar',
  data: {{
    labels: {json.dumps(labels)},
    datasets: [
      {{
        label: 'Prix moyen Concurrent (€)',
        data: {json.dumps(comp_vals)},
        backgroundColor: 'rgba(233,69,96,0.7)',
        borderColor: '#e94560',
        borderWidth: 2,
        borderRadius: 6,
      }},
      {{
        label: 'Notre prix moyen (€)',
        data: {json.dumps(our_vals)},
        backgroundColor: 'rgba(126,200,227,0.7)',
        borderColor: '#7ec8e3',
        borderWidth: 2,
        borderRadius: 6,
      }}
    ]
  }},
  options: {{
    responsive: true,
    plugins: {{
      legend: {{ labels: {{ color:'#ccc' }} }},
      tooltip: {{ callbacks: {{ label: ctx => ctx.parsed.y.toFixed(2) + ' €' }} }}
    }},
    scales: {{
      x: {{ ticks: {{ color:'#aaa' }}, grid: {{ color:'#2a2a40' }} }},
      y: {{
        ticks: {{ color:'#aaa', callback: v => v + ' €' }},
        grid: {{ color:'#2a2a40' }}
      }}
    }}
  }}
}});
</script>
</body>
</html>"""
    return html


# ── MAIN ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\nDémarrage du scraping simulé...")
    products = simulate_scraping()
    print(f"{len(products)} produits collectés depuis la source simulée.")

    alerts = check_alerts(products)
    stats  = category_stats(products)

    print(f"\nStatistiques par catégorie :")
    for cat, v in stats.items():
        print(f"  {cat:20s} -> Concurrent : {v['avg_competitor']}€  |  Nous : {v['avg_ours']}€")

    html = generate_html(products, stats, alerts)
    output_path = "price_analysis.html"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nExport HTML sauvegardé : {output_path}")
    print("Analyse terminée.\n")
