import random
import time


class MockAgent:
    """
    Simule le comportement d'un agent RAG HorRAGor.

    L'objectif n'est PAS de répondre correctement aux questions,
    mais de fournir des réponses suffisamment réalistes pour
    construire une infrastructure d'évaluation et une Quality Gate.
    """

    def __init__(self, seed: int = 42):
        self.random = random.Random(seed)

    def ask(self, question: str) -> dict:
        """
        Simule un appel au chatbot.

        Retourne une structure proche de celle qu'un véritable
        backend HorRAGor pourrait renvoyer.
        """

        start = time.perf_counter()

        q = question.lower()

        # -------------------------------------------------------
        # Détection grossière de la langue
        # -------------------------------------------------------

        language = "en" if any(
            word in q
            for word in [
                "who",
                "what",
                "when",
                "recommend",
                "similar",
                "released",
                "stars",
            ]
        ) else "fr"

        # -------------------------------------------------------
        # Cas d'erreur simulée (~5 %)
        # -------------------------------------------------------

        if self.random.random() < 0.05:

            time.sleep(self.random.uniform(0.1, 0.4))

            return {
                "answer": "",
                "success": False,
                "judge_score": 0.0,
                "hallucination": False,
                "sources": [],
                "language": language,
                "response_time_seconds": round(time.perf_counter() - start, 3),
                "error": "Internal agent error",
            }

        # -------------------------------------------------------
        # Cas de réponse lente (~10 %)
        # -------------------------------------------------------

        if self.random.random() < 0.10:
            time.sleep(self.random.uniform(2.5, 5.5))
        else:
            time.sleep(self.random.uniform(0.15, 0.8))

        # -------------------------------------------------------
        # Hallucination simulée (~12 %)
        # -------------------------------------------------------

        hallucination = self.random.random() < 0.12

        # -------------------------------------------------------
        # Réponses selon le type de question
        # -------------------------------------------------------

        if "réalis" in q or "direct" in q:

            if hallucination:

                answer = (
                    "Ce film a été réalisé par Stanley Kubrick."
                    if language == "fr"
                    else "It was directed by Stanley Kubrick."
                )

                judge = round(self.random.uniform(0.15, 0.45), 2)

            else:

                answer = (
                    "Le réalisateur est disponible dans la base documentaire."
                    if language == "fr"
                    else "The director is available in the knowledge base."
                )

                judge = round(self.random.uniform(0.85, 0.99), 2)

        elif "synopsis" in q:

            answer = (
                "Voici un résumé du film basé sur la documentation disponible."
                if language == "fr"
                else "Here is a short synopsis retrieved from the knowledge base."
            )

            judge = round(self.random.uniform(0.82, 0.98), 2)

        elif "acteur" in q or "cast" in q or "joue" in q or "stars" in q:

            answer = (
                "Les principaux acteurs sont disponibles dans la base."
                if language == "fr"
                else "The main cast is available in the database."
            )

            judge = round(self.random.uniform(0.80, 0.98), 2)

        elif "année" in q or "sorti" in q or "released" in q or "when" in q:

            answer = (
                "L'année de sortie est disponible dans les métadonnées."
                if language == "fr"
                else "The release year is available in the metadata."
            )

            judge = round(self.random.uniform(0.85, 0.99), 2)

        elif (
            "recommande" in q
            or "similar" in q
            or "proche" in q
            or "recommend" in q
        ):

            answer = (
                "Je recommande plusieurs films proches selon la similarité sémantique."
                if language == "fr"
                else "I recommend several semantically similar horror movies."
            )

            judge = round(self.random.uniform(0.80, 0.98), 2)

        else:

            answer = (
                "Je ne dispose pas de suffisamment d'informations."
                if language == "fr"
                else "I don't have enough information."
            )

            judge = round(self.random.uniform(0.55, 0.80), 2)

        # -------------------------------------------------------
        # Sources
        # -------------------------------------------------------

        available_sources = [
            ["Supabase"],
            ["Supabase", "TMDB"],
            ["Supabase", "Wikipedia"],
            ["Supabase", "TMDB", "Wikipedia"],
        ]

        sources = self.random.choice(available_sources)

        # -------------------------------------------------------

        response_time = round(time.perf_counter() - start, 3)

        return {
            "answer": answer,
            "success": True,
            "judge_score": judge,
            "hallucination": hallucination,
            "sources": sources,
            "language": language,
            "response_time_seconds": response_time,
            "answer_length": len(answer),
        }