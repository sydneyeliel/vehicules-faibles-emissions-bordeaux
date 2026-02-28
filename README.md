# 📊 Analyse de la transition vers les véhicules à faibles émissions

## 🎯 Objectif
Analyser l’évolution réelle de la part des véhicules à faibles émissions dans le renouvellement du parc automobile (2020–2025).

## ⚙️ Méthodologie
- Nettoyage des données open data
- Agrégation annuelle des volumes (nbVP, nbVPclean)
- Recalcul du pourcentage réel :
  
  Part = (Σ nbVPclean / Σ nbVP) × 100

⚠️ Le pourcentage est recalculé à partir des volumes totaux pour éviter un biais statistique.

## 📈 Résultat

![Evolution](outputs/evolution_vehicules_propres.png)

La part des véhicules propres progresse fortement depuis 2020, atteignant 38.2 % en 2025.

## 🛠 Technologies
- Python
- Pandas
- Matplotlib

## 🚀 Perspectives
- Analyse par zone réglementaire
- Projection de tendance
- Dashboard interactif