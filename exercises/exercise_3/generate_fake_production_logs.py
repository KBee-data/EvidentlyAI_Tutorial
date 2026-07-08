"""
Generate realistic HorRAGor production traces for Evidently monitoring exercises.

Creates:
    logs/production_traces.jsonl

Run:
    uv run python generate_fake_production_logs.py

The generated data simulates:
- French and English users
- factual questions
- recommendations
- synopsis requests
- age calculations
- retrieval failures
- hallucination prevention through LLM judge
- latency and token metrics
"""

from __future__ import annotations

import json
import random
import uuid
from datetime import datetime, timedelta
from pathlib import Path


random.seed(42)

OUTPUT_DIR = Path(__file__).resolve().parent / "logs"
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "production_traces.jsonl"

N_TRACES = 500


# ---------------------------------------------------------------------
# Horror movie catalogue
# ---------------------------------------------------------------------
# Mix of original titles and French titles when commonly used.

MOVIES = [
    {"title": "Hereditary", "fr": "Hérédité"},
    {"title": "The Witch", "fr": "The Witch"},
    {"title": "The Thing", "fr": "The Thing"},
    {"title": "The Descent", "fr": "The Descent"},
    {"title": "REC", "fr": "REC"},
    {"title": "Candyman", "fr": "Candyman"},
    {"title": "Suspiria", "fr": "Suspiria"},
    {"title": "Midsommar", "fr": "Midsommar"},
    {"title": "Alien", "fr": "Alien"},
    {"title": "The Exorcist", "fr": "L'Exorciste"},
    {"title": "The Shining", "fr": "Shining"},
    {"title": "The Ring", "fr": "Le Cercle"},
    {"title": "Scream", "fr": "Scream"},
    {"title": "Halloween", "fr": "Halloween"},
    {"title": "Psycho", "fr": "Psychose"},
    {"title": "Jaws", "fr": "Les Dents de la mer"},
    {"title": "The Texas Chain Saw Massacre", "fr": "Massacre à la tronçonneuse"},
    {"title": "The Blair Witch Project", "fr": "Le Projet Blair Witch"},
    {"title": "Get Out", "fr": "Get Out"},
    {"title": "Us", "fr": "Us"},
    {"title": "It Follows", "fr": "It Follows"},
    {"title": "The Babadook", "fr": "The Babadook"},
    {"title": "The Others", "fr": "Les Autres"},
    {"title": "The Mist", "fr": "The Mist"},
    {"title": "The Wicker Man", "fr": "Le Dieu d'osier"},
    {"title": "Martyrs", "fr": "Martyrs"},
    {"title": "Inside", "fr": "À l'intérieur"},
    {"title": "Audition", "fr": "Audition"},
    {"title": "Ringu", "fr": "Ring"},
    {"title": "The Grudge", "fr": "The Grudge"},
    {"title": "28 Days Later", "fr": "28 jours plus tard"},
    {"title": "Train to Busan", "fr": "Dernier train pour Busan"},
    {"title": "Let the Right One In", "fr": "Morse"},
    {"title": "A Quiet Place", "fr": "Sans un bruit"},
    {"title": "Sinister", "fr": "Sinister"},
]


# ---------------------------------------------------------------------
# Question templates
# ---------------------------------------------------------------------

FRENCH_TEMPLATES = {
    "fact": [
        "Qui a réalisé {} ?",
        "Qui joue dans {} ?",
        "En quelle année est sorti {} ?",
        "Quel est le genre de {} ?",
        "Quelle est la note de {} ?",
    ],
    "recommendation": [
        "Peux-tu me recommander un film similaire à {} ?",
        "J'ai aimé {}, tu peux me conseiller quelque chose ?",
        "Quels films ressemblent à {} ?",
        "Trouve-moi un film dans le même style que {}.",
    ],
    "wiki": [
        "Quel est le synopsis de {} ?",
        "Peux-tu me raconter l'histoire de {} ?",
        "De quoi parle {} ?",
    ],
    "age": [
        "Quel âge a {} ?",
        "Depuis combien de temps {} existe ?",
    ],
}


ENGLISH_TEMPLATES = {
    "fact": [
        "Who directed {}?",
        "Who stars in {}?",
        "When was {} released?",
    ],
    "recommendation": [
        "Recommend movies similar to {}.",
        "I liked {}, what should I watch next?",
    ],
    "wiki": [
        "What is the plot of {}?",
        "Tell me the story of {}.",
    ],
    "age": [
        "How old is {}?",
    ],
}


# ---------------------------------------------------------------------


def random_timestamp():
    start = datetime.now() - timedelta(days=30)

    return (
        start
        + timedelta(
            seconds=random.randint(
                0,
                30 * 24 * 3600,
            )
        )
    ).isoformat(timespec="seconds")


def generate_question():

    language = "fr" if random.random() < 0.88 else "en"

    movie = random.choice(MOVIES)

    # French users sometimes use original titles
    if language == "fr":
        title_choice = (
            movie["fr"]
            if random.random() < 0.65
            else movie["title"]
        )
        templates = FRENCH_TEMPLATES

    else:
        title_choice = movie["title"]
        templates = ENGLISH_TEMPLATES


    intent = random.choice(
        list(templates.keys())
    )

    question = random.choice(
        templates[intent]
    ).format(title_choice)

    return question, language, intent



def generate_trace():

    question, language, intent = generate_question()


    # Simulate production problems

    retrieval_failure = random.random() < 0.05

    hallucination = (
        random.random() < 0.04
    )


    judge_valid = (
        not hallucination
        and not retrieval_failure
    )


    retries = (
        random.randint(1, 2)
        if not judge_valid
        else 0
    )


    status = (
        "success"
        if judge_valid
        else "fallback"
    )


    tools = []

    if intent in [
        "fact",
        "wiki",
        "age",
    ]:
        tools.append("validate_film")

    if intent == "fact":
        tools.append(
            "query_movie_metadata"
        )

    if intent == "recommendation":
        tools.extend(
            [
                "validate_film",
                "find_similar_horror_movies",
            ]
        )

    if intent == "wiki":
        tools.append(
            "scrape_detailed_synopsis"
        )

    if intent == "age":
        tools.append(
            "calculate_movie_age"
        )


    tool_details = [
        {
            "name": tool,
            "success": not retrieval_failure,
            "duration_ms": random.randint(
                20,
                250,
            ),
        }
        for tool in tools
    ]


    latency = (
        random.randint(400, 1800)
        + len(tools) * 150
    )


    return {
        "timestamp": random_timestamp(),
        "session_id": str(uuid.uuid4()),
        "user_id": f"user_{random.randint(1,100)}",

        "language": language,
        "question": question,

        # internal monitoring metadata
        "intent": intent,

        "status": status,

        "hallucination_detected": hallucination,
        "retrieval_failure": retrieval_failure,

        "judge": {
            "valid": judge_valid,
            "retries": retries,
            "confidence": round(
                random.uniform(
                    0.75,
                    0.99,
                )
                if judge_valid
                else random.uniform(
                    0.30,
                    0.65,
                ),
                2,
            ),
        },

        "performance": {
            "latency_ms": latency,
            "prompt_tokens": random.randint(
                50,
                200,
            ),
            "completion_tokens": random.randint(
                50,
                250,
            ),
        },

        "tools": tool_details,
    }



def main():

    print(
        f"Generating {N_TRACES} HorRAGor traces..."
    )

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8",
    ) as file:

        for _ in range(N_TRACES):

            json.dump(
                generate_trace(),
                file,
                ensure_ascii=False,
            )

            file.write("\n")


    print(
        f"Created {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()