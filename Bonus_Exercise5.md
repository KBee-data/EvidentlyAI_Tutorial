
# BONUS Module 5 — Monitoring Continu en Production (Dashboard)

## Exercice 5.1 — Créer un tableau de bord historique local (Workspace & UI)

### Objectif
Apprendre à collecter et visualiser des métriques de données et de modèles sur la durée. Vous passerez d'une analyse ponctuelle à un système de surveillance continu en créant un Workspace local et en visualisant les tendances à travers l'interface utilisateur d'Evidently.

Vous apprendrez à :
- initialiser un **Workspace** Evidently local et créer un projet ;
- simuler l'arrivée quotidienne de données de production sur plusieurs jours ;
- sauvegarder les rapports quotidiens dans le Workspace ;
- lancer le serveur Evidently local pour analyser les courbes d'évolution temporelles.

---

## Contexte métier
Votre barrière de validation est en place. Cependant, pour anticiper les pannes de capteurs et observer l'usure progressive des turbines, vous souhaitez visualiser la tendance de dérive et de qualité des données sur une période de 10 jours. 

L'objectif est d'identifier si la dérive de la vitesse du vent s'installe progressivement (changement de saison) ou s'il s'agit d'une fluctuation passagère, et de suivre le taux quotidien d'anomalies de tension électrique (`grid_voltage`).

---

## Instructions

1. Créez un script Python nommé `real_time_dashboard.py`.
2. Chargez les données historiques de référence (`data/wind_farm_reference.csv`) et le jeu de données actuel (`data/wind_farm_current.csv`).
3. Divisez le jeu de données actuel (qui comporte 1000 heures de données) en **10 lots consécutifs** (représentant 10 jours de production, soit environ 100 lignes par jour).
4. Initialisez un Workspace local nommé `wind_farm_monitoring` et créez-y un projet intitulé `"Turbine Operations Dashboard"`.
5. Écrivez une boucle qui, pour chacun des 10 jours simulés :
   - Extrait le lot de données du jour correspondant.
   - Génère un Rapport contenant les presets `DataDriftPreset` et `DataSummaryPreset` (en comparant le lot de ce jour au jeu de référence historique).
   - Enregistre ce rapport dans votre Workspace local au sein du projet créé.
6. Configurez les panneaux (panels) de suivi temporel par programmation dans votre script Python en utilisant les classes `line_plot_panel` et `PanelMetric` de l'API moderne d'Evidently (comme réalisé dans l'Exercice 3.2). 

7. Lancez l'interface utilisateur d'Evidently à partir de votre terminal (notez l'utilisation de l'option `--workspace` au lieu de `--path`, obsolète) :
   ```bash
   evidently ui --workspace ./wind_farm_monitoring
   ```

8. Ouvrez l'interface dans votre navigateur (généralement `http://localhost:8000`) et observez votre tableau de bord pré-configuré :
   - L'évolution temporelle de la vitesse moyenne du vent.
   - L'évolution temporelle de la température moyenne.

---

## Diagnostic & Questions d'analyse

1. **Observation des tendances** :
   - Y a-t-il un jour précis où les capteurs ont commencé à envoyer des valeurs de température nulles ? 
   - La dérive globale s'est-elle aggravée avec le temps, ou est-elle restée stable à partir d'un certain seuil ?
2. **Questions d'architecture** :
   - Dans un projet d'entreprise où le volume de données est colossal, est-il viable de conserver un Workspace local basé sur des fichiers HTML/JSON ? 
   - Comment Evidently s'intègre-t-il avec des outils industriels de monitoring comme **Prometheus** et **Grafana** pour centraliser les alertes ?

---

# 📦 Livrables 

Pour valider l'ensemble du module, vous devez remettre un dossier structuré comme suit :


3. **`exercises/exercise_5/`** :
   - `real_time_dashboard.py` (Script de simulation et d'alimentation du Workspace)
   - Le dossier `wind_farm_monitoring/` contenant les données de Workspace générées.
   - Une capture d'écran de votre dashboard configuré dans l'UI d'Evidently.
   - `answers_ex5.md` (Vos réponses aux questions de monitoring continu)
