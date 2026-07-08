# Exercices pratiques — Evidently AI

**Prérequis :**
- Avoir suivi la présentation sur Evidently AI.
- Avoir installé Python 3.11+.
- Avoir installé les dépendances du projet (`uv sync` ou `pip install -r requirements.txt`).
- Avoir cloné ou téléchargé le dossier de l'exercice.

**Niveau :** Intermédiaire

---

# Module 1 — Découverte d'Evidently AI

## Exercice 1.1 — Détecter la dérive de données d'un parc éolien

### Objectif

Découvrir le fonctionnement d'Evidently AI en comparant deux jeux de données :

- un jeu de données de référence (*Reference*)
- un jeu de données de production (*Current*)

Vous apprendrez à :

- charger deux jeux de données avec Pandas ;
- créer un rapport Evidently ;
- utiliser des **presets** ;
- générer un rapport HTML interactif ;
- interpréter les résultats obtenus.

---

## Contexte métier

Vous travaillez chez **GreenGrid Analytics**, une entreprise qui développe des solutions d'intelligence artificielle pour les exploitants de parcs éoliens.

Un modèle de Machine Learning prédit la production électrique des éoliennes afin d'estimer les revenus attendus et d'aider les opérateurs du réseau électrique à planifier la distribution d'énergie.

Depuis plusieurs semaines, les équipes métier remarquent que les prévisions semblent moins fiables qu'auparavant.

Avant de décider de réentraîner le modèle, votre équipe souhaite vérifier si les données actuellement reçues par les capteurs sont toujours similaires à celles utilisées lors de l'entraînement du modèle.

Votre mission consiste à utiliser **Evidently AI** afin de comparer les données historiques (**Reference**) aux données de production (**Current**) et de produire un rapport d'analyse.

---

## Instructions

1. Placez-vous dans le dossier de l'exercice (`cd exercises/exercise_1`), puis générez les jeux de données en exécutant le script fourni :

```bash
uv run python generate_data.py
```

Deux fichiers CSV doivent être créés dans le dossier `data/`.

2. Chargez les deux jeux de données avec Pandas.

3. Convertissez la colonne `timestamp` au format `datetime`.

4. Créez un rapport Evidently permettant d'analyser :
   - la dérive des données
   - un résumé du jeu de données

> Consultez la documentation officielle afin de comprendre le rôle de chaque preset et d'identifier ceux qui sont les plus adaptés pour cette tâche.
**Indice**: les presets disponibles sont listés ici : 
https://docs.evidentlyai.com/metrics/all_presets

5. Exécutez le rapport en comparant les jeux de données **Reference** et **Current**.

6. Exportez le résultat au format HTML.


---

##  Diagnostic & Impact métier

Ouvrez le fichier `wind_farm_drift_report.html` dans votre navigateur et répondez aux questions suivantes en vous appuyant sur le rapport généré.

Rédigez une courte note de diagnostic (5 à 10 mots) répondant aux questions suivantes.

### 1. Diagnostic technique

- Quelles colonnes présentent des problèmes de qualité de données ?
- Quels types d'anomalies observez-vous (valeurs manquantes, valeurs aberrantes, etc.) ?
- Quelles variables présentent une dérive (Data Drift) ?
- En observant les distributions de `wind_speed` et `temperature`, comment les conditions météorologiques semblent-elles avoir évolué entre les données de référence et les données actuelles ?

### 2. Impact métier

Vous êtes ingénieur IA chez **GreenGrid Analytics** et devez présenter vos conclusions au responsable d'exploitation.

Répondez aux questions suivantes :

- Les données actuelles sont-elles suffisamment différentes pour expliquer la baisse de performance du modèle ?
- Recommanderiez-vous de réentraîner immédiatement le modèle ? Pourquoi ?
- Certaines anomalies relèvent-elles plutôt d'un problème de qualité des données que d'un problème de Machine Learning ?
- Quelles actions recommanderiez-vous à l'équipe avant toute mise en production d'un nouveau modèle ?
---

# Module 2 — Automatisation d'un Data Validation Gate & Intégration CI/CD

## Exercice 2.1 — Bloquer automatiquement un pipeline en cas de dérive (Validation Gate)

### Objectif
Dans l'exercice précédent, vous avez généré un rapport HTML afin d'analyser visuellement la qualité des données.

Dans un projet réel, personne n'ouvre ce rapport chaque matin.

Votre objectif est maintenant d'automatiser cette vérification afin qu'un pipeline puisse décider lui-même si les données sont suffisamment fiables pour lancer les prédictions. **En cas d'anomalie, le pipeline doit être automatiquement interrompu.** Vous passerez d'un rapport visuel interactif (pour humain) à un test unitaire automatisé (pour machine). 

Vous apprendrez à :
- explorer les métriques d'Evidently afin d'identifier les indicateurs de qualité et de dérive ;
- automatiser l'analyse d'un rapport de métriques (`Report`) dans un script Python ;
- définir des règles de validation métier par programmation (en extrayant les valeurs réelles calculées) ;
- exporter les résultats au format JSON pour une intégration CI/CD ;
- interrompre automatiquement un pipeline lorsqu'une règle de validation est violée.

---

## Contexte métier
Le responsable de l'exploitation chez **GreenGrid Analytics** est convaincu par votre analyse de l'Exercice 1. Cependant, il ne souhaite pas qu'un ingénieur doive ouvrir manuellement un rapport HTML chaque matin pour vérifier l'état des capteurs et de la dérive.

Il vous demande de mettre en place une **barrière de validation automatique** (Data Validation Gate). Chaque nuit, avant le lancement du modèle de prévision de production, un script doit contrôler la qualité des nouvelles données. Si les données reçues présentent des anomalies critiques (comme des valeurs manquantes ou une dérive trop forte sur les caractéristiques clés), le pipeline doit s'arrêter immédiatement, lever une alerte, et empêcher le modèle de générer des prédictions erronées.

---

## Instructions

1. Placez-vous dans le dossier de l'exercice (`cd exercises/exercise_2`).

2. Créez un script Python nommé `cicd_validation_gate.py`.

3. Chargez les jeux de données de référence (situés dans `../exercise_1/data/wind_farm_reference.csv`) et de production (situés dans `../exercise_1/data/wind_farm_current.csv`).

4. Initialisez un rapport de métriques `Report` contenant des mesures de qualité et de dérive.

5. Définissez au minimum **trois règles de validation métier** en interrogeant programmatiquement les valeurs du rapport. Par exemple : 
   - aucun élément nul dans le jeu de données (`DatasetMissingValueCount().value['count'] == 0`) ;
   - la colonne `wind_speed` ne présente pas de dérive significative (p-value de `ValueDrift(column="wind_speed")` supérieure à 0.05) ;
   - la proportion de caractéristiques présentant une dérive (p-value <= 0.05) ne dépasse pas **30 %**.

### **💡 Indice**

Pour importer les métriques modernes et interroger programmatiquement leurs résultats dans votre script en version 0.7.21 :

```python
from evidently import Report
from evidently.metrics import DatasetMissingValueCount, ValueDrift

# 1. Configurer le rapport avec les métriques souhaitées
report = Report(metrics=[
    DatasetMissingValueCount(),
    ValueDrift(column="wind_speed"),
    # ... autres colonnes
])

# 2. Lancer le calcul
snapshot = report.run(current_data=cur_df, reference_data=ref_df)

# 3. Récupérer les résultats sous forme de dictionnaire Python
metrics_list = snapshot.dict()['metrics']

# 4. Extraire une valeur de métrique spécifique
missing_count = next(m['value']['count'] for m in metrics_list if m['config'].get('type') == 'evidently:metric_v2:DatasetMissingValueCount')
wind_p_value = next(m['value'] for m in metrics_list if m['config'].get('type') == 'evidently:metric_v2:ValueDrift' and m['config'].get('column') == 'wind_speed')
```

6. Implémentez la logique de validation automatique en fonction des résultats extraits :
   - Si tous les critères sont respectés, affichez un message confirmant la réussite et terminez avec un code de retour `0`.
   - Si un ou plusieurs critères échouent, le script doit :
     - exporter les résultats bruts dans un fichier `validation_results.json` via `snapshot.save_json("validation_results.json")` ;
     - afficher un message d'erreur listant les règles violées ;
     - lever une exception (`ValueError` ou `RuntimeError`) afin d'arrêter le script avec un code de sortie différent de zéro.

7. Exécutez votre script et vérifiez son comportement avec les données fournies.

---

## Diagnostic & Questions d'intégration

Après avoir exécuté votre script avec les données fournies à l'Exercice 1, répondez aux questions suivantes :

1. **Analyse des résultats** :
   - Quels règles de votre Validation Gate se sont déclenchées ?
   - Les seuils que vous avez choisis vous semblent-ils réalistes ? Pourquoi ?
   - Avez-vous choisi de surveiller la dérive de `wind_speed` ? Si oui, pourquoi cette règle s'est-elle déclenchée alors qu'il s'agit d'une variable physique ?
   - Quelles autres métriques ajouteriez-vous dans un contexte industriel ?
  


2. **Architecture MLOps** :
   - À quel endroit d'un pipeline CI/CD placeriez-vous cette étape de validation ?
    - Pourquoi est-il préférable d'interrompre automatiquement un pipeline plutôt que d'attendre une vérification humaine ?
   - Comment exploiteriez-vous le fichier `validation_results.json` (quel outil d'orchestration, ex. Apache Airflow, Prefect, Kubeflow pour envoyer des alertes en temps réel sur Discord ou Slack) en cas d'échec ?
   - Ce script permet-il de garantir que le modèle reste performant ? Pourquoi ?

--- 



# Module 3 — Monitoring d'un Agent RAG en Production

## Exercice 3.1 — Évaluer la qualité des réponses d'un chatbot RAG avec Evidently

### Objectif

Dans les exercices précédents, vous avez utilisé Evidently pour surveiller la qualité des données utilisées par un modèle Machine Learning.

Dans un projet d'intelligence artificielle générative, la problématique est différente : il ne suffit pas de vérifier les données d'entrée. Il faut également surveiller la qualité des réponses produites par l'agent IA.

Votre objectif est maintenant d'utiliser Evidently afin d'analyser les performances d'un agent conversationnel RAG en production.

Vous passerez d'un suivi classique des données tabulaires à un suivi d'une application IA générative (*LLMOps monitoring*).

Vous apprendrez à :

- charger et analyser des logs de production générés par un agent RAG ;
- transformer des traces conversationnelles JSONL en DataFrame Pandas exploitable ;
- identifier les métriques importantes pour évaluer un chatbot IA ;
- créer un rapport Evidently de suivi de qualité ;
- interpréter les résultats d'un monitoring LLM dans un contexte métier.


---

## Contexte métier

Votre équipe vient de mettre en production **HorRAGor Bot**, un agent conversationnel spécialisé dans les films d'horreur.

L'application permet aux utilisateurs de poser des questions en langage naturel et utilise une architecture RAG :

- un LLM local pour générer les réponses ;
- une base documentaire de films ;
- un système de recherche vectorielle pour retrouver les informations pertinentes ;
- un mécanisme de validation afin de limiter les hallucinations.

Après quelques jours d'utilisation, l'équipe souhaite répondre aux questions suivantes :

- Les utilisateurs obtiennent-ils des réponses fiables ?
- Le temps de réponse reste-t-il acceptable ?
- Le système génère-t-il des erreurs plus fréquemment dans certains cas ?
- La qualité des réponses évolue-t-elle avec le temps ?

Dans un environnement réel, ces informations proviendraient des logs générés automatiquement par l'application.

Pour cet exercice, vous allez travailler avec un jeu de logs de production simulés.


---

### Préparation des données

Le dossier fourni contient un script permettant de générer des traces utilisateurs simulées :

```bash
uv run python generate_fake_production_logs.py
```

Le script génère le fichier :
```bash
logs/production_traces.jsonl
```

Chaque ligne correspond à **une interaction utilisateur** avec HorRAGor.

Exemple de structure :

```JSON 
      {
      "timestamp": "2026-01-15T10:23:12",
      "language": "fr",
      "user_question": "Qui a réalisé le film The Witch ?",
      "response_time_seconds": 2.4,
      "retrieved_documents": 5,
      "judge_score": 0.92,
      "success": true
      }
```

Les champs disponibles représentent différents aspects de l'expérience utilisateur :

| Champ                   | Description                                      |
| ----------------------- | ------------------------------------------------ |
| `timestamp`             | Date de la requête                               |
| `language`              | Langue détectée de l'utilisateur                 |
| `user_question`         | Question envoyée au chatbot                      |
| `response_time_seconds` | Temps de génération de la réponse                |
| `retrieved_documents`   | Nombre de documents retrouvés par le système RAG |
| `judge_score`           | Score simulé de validation de la réponse         |
| `success`               | Indique si la requête a abouti correctement      |


## Instructions

### 1. Préparer l'environnement 

Le dossier de l'exercice contient un script permettant de simuler des traces utilisateurs issues de l'utilisation du chatbot HorRAGor.

Ces traces représentent plusieurs centaines d'interactions avec l'agent en production.

Placez-vous dans le dossier de l'exercice (`cd exercises/exercise_3`), puis lancez le script suivant :

```bash
uv run python generate_fake_production_logs.py
```

Le script génère automatiquement le fichier :
`logs/production_traces.jsonl`


Vous devriez retrouver la structure suivante : 

```
exercise_3/
├── generate_fake_production_logs.py
└── logs/
    └── production_traces.jsonl
```


### 2. Charger les logs de production

Créez un script Python nommé :  `evaluate_horragor.py`


Chargez le fichier JSONL avec Pandas.

Vous devrez notamment :

- convertir le champ `timestamp` en `datetime` ;
- vérifier le nombre de conversations analysées ;
- afficher les premières lignes du DataFrame ;
- identifier les colonnes disponibles.

Exemple :

```python
import pandas as pd

df = pd.read_json("logs/production_traces.jsonl", lines=True)

# Flattening to match the exercise schema
df['user_question'] = df['question']
df['response_time_seconds'] = df['performance'].apply(lambda x: x['latency_ms'] / 1000.0)
df['judge_score'] = df['judge'].apply(lambda x: x['confidence'])
df['success'] = df['status'] == 'success'

# Drop nested dictionary/list columns to prevent TypeError in Evidently
df = df.drop(columns=['judge', 'performance', 'tools'], errors='ignore')

df["timestamp"] = pd.to_datetime(df["timestamp"])

print(df.head())
```

> 💡 **Tip :** Il est nécessaire de supprimer les colonnes d'origine contenant des dictionnaires ou des listes (`judge`, `performance`, `tools`) après avoir extrait les métriques. Si vous les conservez, Pandas lèvera une erreur `TypeError: unhashable type: 'dict'` lors des calculs de statistiques d'Evidently.

### 3. Explorer les métriques de qualité d'un agent RAG

Avant de créer votre rapport Evidently, analysez les données disponibles.

Répondez aux questions suivantes :

- Quelle proportion des conversations ont échoué ?
- Quel est le temps moyen de réponse du chatbot ?
- Quelle est la distribution du score du juge (`judge_score`) ?
- Certaines langues semblent-elles produire plus d'erreurs ?
- Existe-t-il des requêtes nécessitant beaucoup de documents récupérés ?

---

### 4. Créer un rapport Evidently

Créez un rapport permettant de surveiller la qualité globale de l'application.

Votre rapport devra inclure des métriques permettant d'analyser :

- la qualité des réponses (`judge_score`) ;
- les performances techniques (`response_time_seconds`) ;
- les erreurs applicatives (`success`) ;
- la distribution des requêtes utilisateurs.

Exportez votre rapport au format HTML : `horragor_quality_report.html`



### **💡 Indice** 
Dans un système RAG réel, les métriques surveillées ne sont pas uniquement liées au modèle.  
On surveille également :  
- la récupération documentaire (retrieval) ;  
- la latence ;  
- les erreurs ;  
- les changements dans les comportements utilisateurs.

---

### 5. Identifier des problèmes potentiels

Modifiez votre analyse afin d'identifier automatiquement :

- les réponses trop lentes ;  
- les scores du juge trop faibles ;  
- les périodes où le nombre d'échecs augmente ;  
- les différences entre utilisateurs francophones et anglophones.

Vous pouvez définir vos propres seuils métier.

**Exemples :**  
- une réponse prenant plus de 5 secondes est considérée comme lente ;  
- un score inférieur à 0.7 indique un risque d'hallucination ;  
- plus de 10 % d'échecs nécessite une investigation.

---

## Diagnostic & Questions métier

Après avoir généré votre rapport : **`horragor_quality_report.html`**  
rédigez une courte note d'analyse (5 à 10 points clés).

---

### 1. Analyse de la qualité du chatbot

Répondez aux questions suivantes :

- Quel est le taux global de réussite du chatbot ?  
- La qualité des réponses semble-t-elle satisfaisante selon le score du juge ?  
- Certaines requêtes semblent-elles plus difficiles à traiter ?  
- Le temps de réponse moyen est-il acceptable pour une application conversationnelle ?  
- Quelles métriques vous semblent les plus importantes pour surveiller un agent RAG en production ?

---

### 2. Analyse LLMOps

Un responsable produit vous demande si HorRAGor peut être déployé à grande échelle.  
Répondez aux questions suivantes :

- Pourquoi surveiller un agent RAG est-il différent du monitoring d'un modèle Machine Learning classique ?  
- Peut-on considérer qu'un score élevé du juge garantit que toutes les réponses sont correctes ? Pourquoi ?  
- Quelles informations supplémentaires (comme les logs d'évaluation intermédiaires ou les chunks documentaires récupérés) recommanderiez-vous d'enregistrer pour améliorer ce monitoring ?  


## Livrables

Vous devez fournir :
```
exercise_3/
├── generate_fake_production_logs.py
├── logs/
│   └── production_traces.jsonl
├── evaluate_horragor.py
├── horragor_quality_report.html
└── diagnostic_memo.md
```



## Exercice 3.2 — Créer un dashboard de monitoring continu avec Evidently UI

### Objectif

Dans l'exercice précédent, vous avez analysé un instantané de la qualité des réponses produites par l'agent HorRAGor.

Cependant, en production, une application IA doit être surveillée dans le temps.

Un chatbot peut fonctionner correctement aujourd'hui et se dégrader progressivement dans les jours suivants :

- les utilisateurs peuvent poser de nouveaux types de questions ;
- le temps de réponse peut augmenter ;
- le taux d'erreur peut progresser ;
- la qualité des réponses peut diminuer.

Votre objectif est maintenant de mettre en place un système de **monitoring continu** avec Evidently UI.

Vous allez simuler plusieurs jours d'utilisation de HorRAGor et construire un tableau de bord permettant de suivre l'évolution des performances de l'agent.

Vous apprendrez à :

- simuler l'arrivée quotidienne de nouvelles données de production ;
- générer plusieurs évaluations Evidently dans le temps ;
- utiliser un Workspace Evidently local ;
- visualiser l'évolution des métriques dans Evidently UI ;
- interpréter des tendances de dégradation d'un agent RAG.


---

## Contexte métier

Après votre première analyse de qualité, l'équipe GreenGrid Analytics souhaite maintenant mettre en place un véritable suivi opérationnel de HorRAGor.

Le responsable produit vous explique :

> "Nous ne voulons pas seulement savoir si le chatbot fonctionne aujourd'hui. Nous voulons détecter rapidement une dégradation progressive de la qualité."

L'équipe souhaite notamment surveiller :

- le temps moyen de réponse du chatbot ;
- le taux d'échec des conversations ;
- l'évolution du score de validation anti-hallucination ;
- les habitudes des utilisateurs (langue, type de questions).


Votre mission est de créer un tableau de bord permettant aux équipes techniques et métier de suivre ces indicateurs.


---

## Préparation des données

Vous allez utiliser le fichier généré dans l'exercice précédent :

```text
logs/production_traces.jsonl
```

Ce fichier représente plusieurs centaines de conversations HorRAGor.

Dans un environnement réel, ces données arriveraient progressivement chaque jour.

Pour simuler ce comportement, vous allez découper les logs existants en plusieurs périodes.

## Instructions

### 1. Créer des lots quotidiens de production

Le script Python `create_daily_batches.py` est déjà fourni dans votre dossier pour réaliser cette division. Il effectue les actions suivantes :
   1. Charger le fichier : `logs/production_traces.jsonl`
   2. Trier les conversations par date (`timestamp`)
   3. Diviser les données en **10 lots** représentant **10 jours d'utilisation**
   4. Sauvegarder les fichiers générés :

   ``` 
   logs/daily_batches/

   ├── day_01.jsonl
   ├── day_02.jsonl
   ├── day_03.jsonl
   ...
   └── day_10.jsonl
   ```

Chaque fichier représente une journée de production simulée.

---

## 2. Créer un Workspace Evidently

Créez un nouveau script : `monitoring_dashboard.py`


Votre script doit :

1. Charger les données de référence  
  → Dans cet exercice, les premiers jours peuvent servir de référence (ex. : `day_01.jsonl` sera utilisé comme période de comparaison).
  
2. Initialiser un Workspace Evidently local dans le dossier : `horragor_monitoring/`

3. Créer un projet nommé : `HorRAGor Production Monitoring`

### **💡 Indice**

Pour manipuler le Workspace, enregistrer des snapshots de rapports et configurer le Dashboard de votre projet en version 0.7.21 :

```python
from evidently.ui.workspace import Workspace
from evidently.sdk.models import PanelMetric
from evidently.sdk.panels import line_plot_panel

# 1. Initialiser le Workspace local
ws = Workspace.create("horragor_monitoring")

# 2. Créer ou charger le projet
project = ws.create_project("HorRAGor Production Monitoring")

# [Boucle temporelle] : 
# 3. Exécuter un rapport et récupérer le snapshot (report.run renvoie un objet Snapshot)
# Remarque : Pour tracer des courbes temporelles de moyennes de colonnes (MeanValue), 
# ajoutez l'instance MeanValue(column="nom_de_colonne") dans la liste des metrics de votre Report.
snapshot = report.run(reference_data=ref_df, current_data=df)

# 4. Enregistrer le snapshot dans le projet du Workspace
ws.add_run(project.id, snapshot)

# 5. Configurer le Dashboard (à la fin de la boucle ou du script)
project.dashboard.clear_dashboard()

# Ajouter un graphique linéaire de la latence
project.dashboard.add_panel(
    line_plot_panel(
        title="Latence moyenne (secondes)",
        size="half",
        values=[
            PanelMetric(
                metric="MeanValue",
                metric_labels={"column": "response_time_seconds"},
                legend="Latence"
            )
        ]
    )
)

# Ajouter un graphique linéaire des scores du juge
project.dashboard.add_panel(
    line_plot_panel(
        title="Score moyen du juge",
        size="half",
        values=[
            PanelMetric(
                metric="MeanValue",
                metric_labels={"column": "judge_score"},
                legend="Confiance"
            )
        ]
    )
)

project.save()
```

---

### 3. Générer des rapports quotidiens

Votre script doit parcourir les **10 jours simulés**.  
Pour chaque journée :

- charger le fichier JSON correspondant ;
- comparer les données du jour avec la référence ;
- générer un rapport Evidently ;
- enregistrer le résultat dans le Workspace.

Votre monitoring doit permettre de suivre notamment :

- l'évolution du temps de réponse (`response_time_seconds`) ;
- l'évolution du taux d'échec (`success`) ;
- l'évolution du score du juge (`judge_score`) ;
- l'évolution de la répartition des langues (`language`).

---

### 4. Lancer Evidently UI

Depuis votre terminal :
```bash
evidently ui --workspace ./horragor_monitoring
```
L'interface sera accessible depuis votre navigateur : `http://localhost:8000`


Explorez votre dashboard. Créez des visualisations permettant de répondre aux questions métier :

- Le chatbot devient-il plus lent avec le temps ?
- Le nombre de réponses incorrectes augmente-t-il ?
- Le score anti-hallucination diminue-t-il progressivement ?
- Les utilisateurs changent-ils de comportement ?

---

## Diagnostic & Questions métier

Après avoir configuré votre dashboard, rédigez une analyse de **5 à 10 points**.

---

### 1. Analyse des tendances

Répondez aux questions suivantes :

- Quelle évolution observez-vous concernant le temps moyen de réponse ?
- Le taux d'échec reste-t-il stable pendant les 10 jours ?
- Le score moyen du juge montre-t-il une amélioration ou une dégradation ?
- Identifiez-vous une journée particulière nécessitant une investigation ?

---

### 2. Analyse production & MLOps

Le responsable technique vous demande votre avis avant une mise en production à grande échelle.

Répondez aux questions suivantes :

- Pourquoi un dashboard historique est-il plus utile qu'un simple rapport HTML généré une seule fois ?
- Quelles métriques surveilleriez-vous quotidiennement pour un agent RAG en production ?
- Une augmentation du temps de réponse signifie-t-elle forcément que la qualité des réponses diminue ?
- Quelles actions mettriez-vous en place si le score anti-hallucination diminuait progressivement ?
- Dans une architecture réelle, qui devrait consulter ce dashboard : développeurs, data scientists, équipe produit, ou tous les acteurs ? Pourquoi ?

---

## Livrables

Vous devez fournir :

- les 10 lots quotidiens ;
- le Workspace Evidently ;
- les rapports quotidiens ;
- le script de monitoring ;
- l’analyse métier (200–300 mots).


---

# Module 4 — Tests automatisés & CI/CD d'un Agent RAG

## Exercice 4.1 — Mettre en place une barrière qualité avant déploiement (LLMOps Gate)

### Objectif

Dans les exercices précédents, vous avez mis en place :

- une analyse de qualité des données avec Evidently ;
- une validation automatique des données avant exécution d'un pipeline ;
- un monitoring continu d'un agent RAG avec un dashboard.

Cependant, une application IA peut également se dégrader au niveau de son comportement.

Une modification du prompt, du modèle LLM, de la base documentaire ou du système de recherche peut provoquer :

- davantage d'hallucinations ;
- des réponses moins pertinentes ;
- une augmentation des erreurs ;
- une baisse de satisfaction utilisateur.

Votre objectif est maintenant de créer une **barrière de validation automatique pour HorRAGor** avant une mise en production.

Vous allez transformer des critères métier en tests automatisés capables d'accepter ou de bloquer une nouvelle version de l'agent.

Vous apprendrez à :

- écrire des tests automatisés pour une application RAG ;
- évaluer automatiquement la qualité des réponses générées ;
- utiliser Evidently pour analyser des métriques de qualité ;
- définir des seuils métier ;
- interrompre un pipeline CI/CD lorsqu'une régression est détectée.


---

## Contexte métier

L'équipe HorRAGor prépare une nouvelle version de son agent conversationnel.

Plusieurs améliorations sont prévues :

- changement du prompt système ;
- mise à jour du modèle Ollama ;
- ajout de nouveaux films dans la base documentaire ;
- amélioration du moteur de recherche vectorielle.

Avant de déployer cette nouvelle version, l'équipe souhaite vérifier qu'elle ne dégrade pas l'expérience utilisateur.

Le responsable technique vous demande de créer une **Quality Gate automatique**.

Avant chaque déploiement :

1. un ensemble de questions de référence est envoyé au chatbot ;
2. les réponses obtenues sont analysées ;
3. les métriques qualité sont comparées aux seuils attendus ;
4. le pipeline continue uniquement si les critères sont respectés.


---

## Environnement fourni

Afin de permettre l'exécution des tests sans dépendre du modèle LLM local, de Supabase ou des services externes, un agent simulé est fourni dans le dossier de l'exercice.

Cette classe `MockAgent` reproduit différents comportements possibles d'un agent RAG en production :

- réponse correcte avec sources disponibles ;
- réponse avec informations insuffisantes ;
- hallucination volontaire ;
- erreur technique ;
- réponse lente ;
- réponse dans différentes langues.

Pour simuler le fonctionnement réel de HorRAGor, `MockAgent` renvoie également un `judge_score`, représentant le verdict d'un juge LLM évaluant la qualité de la réponse.

Vous devez utiliser cette classe pour construire votre système d'évaluation.

L'objectif de cet exercice n'est donc pas de tester la qualité réelle du modèle LLM, mais de construire une **infrastructure d'évaluation automatique** similaire à celle utilisée en production.

---


## Préparation des données

Le dossier fourni contient un fichier `mock_agent.py` ainsi qu'un jeu de tests `evaluation_dataset.jsonl` représentant des conversations attendues.

Structure :

```text
exercise_4/
├── mock_agent.py
├── evaluation_dataset.jsonl
├── evaluate_horragor_quality.py
└── tests/
```


Le fichier `mock_agent.py` contient une classe `MockAgent` permettant de simuler les réponses du chatbot.

Vous devez importer cette classe dans votre script d'évaluation :

```python
from mock_agent import MockAgent

agent = MockAgent()
```

Le fichier `evaluation_dataset.jsonl` contient les questions de référence qui seront envoyées à l'agent ainsi que quelques informations attendues permettant d'évaluer les réponses.

Exemple :

```json
{
  "question": "Qui a réalisé le film Suspiria ?",
  "expected_topic": "director",
  "expected_language": "fr",
  "expected_source": true
}
```

Vous pourrez ensuite appeler l'agent comme un véritable chatbot :

```Python 
response = agent.ask(question)
```

Le `MockAgent` renvoie une réponse simulée accompagnée de plusieurs informations utiles à l'évaluation, par exemple :

```python
{
    "answer": "Suspiria a été réalisé par Dario Argento.",
    "judge_score": 0.98,
    "response_time_seconds": 0.62,
    "sources": ["Supabase"],
    "language": "fr",
    "success": True,
}
```


Votre script d'évaluation doit fonctionner indépendamment du modèle LLM réel.

Les questions dans le jeu de tests représentent un ensemble de scénarios importants que l'agent doit réussir.

## Instructions

1. Placez-vous dans le dossier de l'exercice (`cd exercises/exercise_4`).

2. Charger le dataset d'évaluation

   Chargez le fichier : `evaluation_dataset.jsonl`

   Chaque ligne contient une question utilisateur et des informations attendues permettant d'évaluer la réponse.

   Exemple :
   ```json
   {
     "question": "Qui a réalisé Suspiria ?",
     "expected_language": "fr",
     "expected_source": true,
     "expected_topic": "director"
   }
   ```

3. Initialiser l'agent simulé

Importez la classe `MockAgent` fournie et utilisez-la pour répondre automatiquement aux questions du dataset.

### 4. Créer un script d'évaluation

Créez le script : `evaluate_horragor_quality.py`

Ce script doit :

- charger le dataset `evaluation_dataset.jsonl` ;
- initialiser le `MockAgent` ;
- exécuter les questions d'évaluation ;
- collecter les réponses générées ;
- calculer les métriques de qualité ;
- produire un rapport Evidently à partir des métriques collectées.


### 5. Exécuter automatiquement les scénarios d'évaluation

Pour chaque question du dataset :

   - envoyez la question au MockAgent ;
   - récupérez la réponse générée ;
   - mesurez les métriques définies dans votre protocole d'évaluation.


#### Exemple de métriques collectées

| Métrique              | Description                                 |
|-----------------------|---------------------------------------------|
| response_time_seconds | Temps nécessaire pour répondre              |
| judge_score           | Score de validation de la réponse           |
| success               | Réponse obtenue ou erreur                   |
| answer_length         | Taille de la réponse générée                |


### Métriques de qualité à calculer

Votre script doit calculer au minimum :

- **Taux de réussite des réponses**
    - proportion de réponses considérées correctes ;

- **Taux d'hallucination**
    - proportion de réponses contenant des informations non justifiées ;

- **Temps de réponse**
    - durée moyenne d'exécution de l'agent ;

- **Taux d'erreur technique**
    - nombre d'appels ayant provoqué une exception ;

- **Répartition linguistique**
    - langue détectée dans les réponses générées.

Les métriques sont calculées par votre script Python, puis visualisées avec Evidently.

---

### 6. Générer un rapport `Report` d'Evidently

À partir des résultats d'évaluation collectés dans votre DataFrame, créez un rapport `Report` pour automatiser la validation par rapport aux exigences qualité.

Configurez les métriques en utilisant des classes adaptées (telles que `MeanValue` et `MinValue` du module `evidently.metrics`).

---

### 7. Configurer les métriques et seuils de qualité

Ajoutez des métriques à votre rapport pour évaluer les critères suivants :

- Le score moyen du juge (`MeanValue(column="judge_score")`) ;
- Le taux de réussite des requêtes (`MeanValue(column="success")`) ;
- Le temps moyen de réponse (`MeanValue(column="response_time_seconds")`) ;
- Le score minimum du juge (`MinValue(column="judge_score")`).

---

## 8. Implémenter une Quality Gate automatique

Ajoutez la logique de validation automatisée dans votre script :

- Exécutez le rapport sur votre DataFrame de résultats (en passant vos données dans `current_data`).
- Extrayez le dictionnaire des résultats via `snapshot = report.run(...)` puis `snapshot.dict()['metrics']`.
- Extrayez programmatiquement les valeurs réelles calculées pour vérifier si tous vos critères de qualité sont respectés.

#### Si la validation réussit :
- Affichez : **`Quality Gate passed – deployment authorized`**
- Terminez proprement le script (code de sortie `0`).

#### Si un ou plusieurs critères échouent :
Le script doit :
- Exporter les résultats bruts dans `quality_gate_results.json` à l'aide de `snapshot.save_json("quality_gate_results.json")`.
- Exporter le rapport visuel dans `horragor_quality_gate_report.html` à l'aide de `snapshot.save_html("horragor_quality_gate_report.html")`.
- Afficher les critères en échec dans la console (ex: la latence ou le taux d'hallucinations dépasse la limite).
- Lever une exception Python (`RuntimeError`) pour arrêter le pipeline et retourner un code de sortie différent de zéro.

L'objectif est de simuler un blocage de déploiement en CI/CD.

---

## 9. Ajouter des tests automatisés avec pytest

Créez deux fichiers de tests :
 ```
 tests/
├── test_quality_gate.py
└── test_regression.py
```

Votre suite de tests doit vérifier :

   - les seuils minimums de qualité sont respectés (ex: une réponse correcte passe la validation tandis qu'une réponse avec un score trop faible est rejetée);
   - qu’une réponse trop lente déclenche une erreur ;
   - qu’une réponse vide est considérée comme un échec ;
   - une dégradation importante des performances provoque un échec ;
   - le pipeline peut être bloqué automatiquement en cas de régression.
   

#### Exemple :

```python
def test_low_quality_answer_fails():
    ...
```

Lancez les tests : `pytest`

## Diagnostic & Questions MLOps

### 1. Analyse des résultats

Répondez aux questions suivantes :

- Quels critères ont été respectés ou rejetés ?
- Les seuils choisis vous semblent-ils adaptés à une application réelle ?
- Quelle métrique est la plus importante pour un chatbot RAG : vitesse, pertinence ou absence d’hallucination ? Pourquoi ?
- Pourquoi un test automatisé est-il préférable à une validation humaine avant chaque déploiement ?

---

### 2. Architecture CI/CD

Expliquez comment intégrer cette Quality Gate dans un projet professionnel.

Questions :

   - À quel moment du pipeline CI/CD placeriez-vous ces tests ?
   - Que devrait-il se passer lorsqu’un test échoue ?
   - Pourquoi est-il dangereux de déployer une nouvelle version d’un agent IA sans tests de régression ?
   - Comment connecteriez-vous cette validation à GitHub Actions, GitLab CI ou un autre outil CI/CD ?
   - Quelles autres vérifications ajouteriez-vous avant un déploiement en production ?


---

# Livrables

Vous devez fournir :
```exercise_4/

├── mock_agent.py  # fourni
├── evaluation_dataset.jsonl  # fourni
├── evaluate_horragor_quality.py    # script principal à créer
├── horragor_quality_gate_report.html
├── quality_gate_results.json
├── answers_ex4.md
└── tests/
    ├── test_quality_gate.py
    └── test_regression.py
```