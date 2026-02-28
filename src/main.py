import sys
import os
import pandas as pd
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding='utf-8')

# ----------------------------
# 1️⃣ Chargement des données
# ----------------------------
df = pd.read_csv("bordeaux_vehicules.csv", encoding="utf-8", low_memory=False)

# Nettoyage des noms de colonnes
df.columns = [c.strip() for c in df.columns]

# ----------------------------
# 2️⃣ Conversion des types
# ----------------------------
df["annee"] = pd.to_numeric(df["annee"], errors="coerce")
df["nbVP"] = pd.to_numeric(df["nbVP"], errors="coerce")
df["nbVPclean"] = pd.to_numeric(df["nbVPclean"], errors="coerce")

# Suppression lignes inutiles
df = df.dropna(subset=["annee", "nbVP", "nbVPclean"])

# Garder années récentes
df = df[df["annee"] >= 2015]

# ----------------------------
# 3️⃣ Agrégation réelle (correcte)
# ----------------------------
df_grouped = (
    df.groupby("annee")
      .agg({
          "nbVP": "sum",
          "nbVPclean": "sum"
      })
      .reset_index()
      .sort_values("annee")
)

# Recalcul propre du pourcentage
df_grouped["part_propre_pct"] = (
    df_grouped["nbVPclean"] / df_grouped["nbVP"] * 100
)

print("\nDonnées agrégées :")
print(df_grouped)

# ----------------------------
# 4️⃣ Graphique professionnel
# ----------------------------
plt.style.use("ggplot")

plt.figure(figsize=(8,5))
plt.plot(df_grouped["annee"], df_grouped["part_propre_pct"], 
         marker="o", linewidth=2)

plt.title("Évolution réelle de la part des véhicules propres")
plt.xlabel("Année")
plt.ylabel("Part (%)")
plt.xticks(df_grouped["annee"])
plt.grid(True, alpha=0.3)

# Annotation des points
for x, y in zip(df_grouped["annee"], df_grouped["part_propre_pct"]):
    plt.annotate(f"{y:.1f}%", (x, y),
                 textcoords="offset points",
                 xytext=(0,6),
                 ha="center",
                 fontsize=8)

plt.tight_layout()
plt.savefig("evolution_vehicules_propres.png", dpi=200)
plt.show()

print("\nGraphique sauvegardé :", os.path.abspath("evolution_vehicules_propres.png"))