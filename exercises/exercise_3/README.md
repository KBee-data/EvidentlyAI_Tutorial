# Exercise 3 — Monitoring d'un Agent RAG en Production 👻

## Objectif

Dans cet exercice, vous allez apprendre à surveiller un agent conversationnel RAG en production.

Un chatbot peut continuer à fonctionner techniquement tout en se dégradant progressivement :

- réponses moins pertinentes ;
- augmentation des hallucinations ;
- temps de réponse plus longs ;
- erreurs techniques ;
- changement de langue inattendu.

Votre objectif est de construire une première couche de **monitoring LLMOps** avec Evidently à partir de traces d'utilisation simulées de l'agent HorRAGor.

---

# Structure du dossier

```text
exercise_3/

├── generate_fake_production_logs.py
├── create_daily_batches.py
├── evaluate_horragor.py        # à créer par les étudiants
├── logs/
│   └── production_traces.jsonl
└── ...

```

Préparation de l'environnement

Les traces utilisateurs utilisées dans cet exercice sont simulées.

Aucun accès à HorRAGor, Ollama, Supabase ou une API externe n'est nécessaire.

Les scripts fournis permettent de générer un historique de conversations similaire à celui qu'un agent RAG pourrait produire en production.

1. Générer les traces de production

Exécutez :

python generate_fake_production_logs.py

Cette commande génère :

logs/
└── production_traces.jsonl

Ce fichier contient des traces JSON représentant des interactions utilisateurs avec l'agent.

Chaque ligne correspond à une requête utilisateur.

Exemple :

{
  "timestamp": "2026-01-15T10:32:21",
  "question": "Qui a réalisé Suspiria ?",
  "answer": "Le réalisateur est disponible dans la base documentaire.",
  "language": "fr",
  "judge_score": 0.94,
  "hallucination": false,
  "response_time_seconds": 0.72,
  "success": true
}
2. Préparer les lots journaliers

Dans un environnement réel, les logs arrivent progressivement.

Pour simuler cette situation, découpez les traces en plusieurs journées :

python create_daily_batches.py

Le script génère :

logs/
└── daily_batches/
    ├── day_01.jsonl
    ├── day_02.jsonl
    ├── ...
    └── day_10.jsonl

Chaque fichier représente une journée de production.
