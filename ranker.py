import os
os.environ["TOKENIZERS_PARALLELISM"] = "true"

import torch
import numpy as np
from sentence_transformers import SentenceTransformer

torch.set_num_threads(os.cpu_count())


class HybridRanker:

    def __init__(self, model_name="paraphrase-MiniLM-L3-v2"):

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        print(f"\nUsing Device: {self.device}")

        self.model = SentenceTransformer(
            model_name,
            device=self.device
        )

        self.model.max_seq_length = 64

    def calculate_scores(self, candidates, jd_text):

        print("\nEncoding Job Description...")

        jd_embedding = self.model.encode(
            jd_text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        print("Preparing Candidate Text...")

        candidate_texts = []

        for c in candidates:

            text = (
                f"{c['title']} "
                f"{c['headline']} "
                f"{c['summary']} "
                f"Skills: {', '.join(c['skills'])} "
                f"{c['career_history_text']} "
                f"{c['education_text']}"
            )

            candidate_texts.append(text)

        print(f"\nEncoding {len(candidate_texts)} Candidates...")

        candidate_embeddings = self.model.encode(
            candidate_texts,
            batch_size=1024,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        similarities = np.dot(candidate_embeddings, jd_embedding)

        results = []

        for sim, c in zip(similarities, candidates):

            semantic_score = max(0.0, min(1.0, float(sim)))

            score_semantic = semantic_score * 40

            score_experience = (
                min(1.0, c["exp"] / 12.0)
            ) * 15

            score_skills = (
                min(1.0, c["matched_skills_count"] / 12.0)
            ) * 15

            score_career = (
                min(
                    1.0,
                    len(c["career_history_text"].split()) / 300
                )
            ) * 10

            score_github = (
                c["github_score"] / 100.0
            ) * 5

            score_assessment = (
                c["assessment_avg"] / 100.0
            ) * 5

            score_profile = (
                c["profile_completeness"]
            ) * 5

            behavioral_avg = (
                c["recruiter_response_rate"] +
                c["interview_completion_rate"] +
                c["offer_acceptance_rate"]
            ) / 3

            score_behavior = behavioral_avg * 5

            final_score = (
                score_semantic +
                score_experience +
                score_skills +
                score_career +
                score_github +
                score_assessment +
                score_profile +
                score_behavior
            )

            final_score = max(
                0.0,
                min(1.0, final_score / 100.0)
            )

            top_skills = (
                ", ".join(c["skills"][:3])
                if c["skills"]
                else "Not Specified"
            )

            reasoning = (
              f"This candidate shows {semantic_score*100:.1f}% contextual alignment with the job requirements. "
              f"Has {c['exp']:.1f} years of relevant experience. "
              f"Core strengths include: {top_skills}. "
              f"Technical engagement (GitHub): {c['github_score']:.0f}. "
              f"Responsiveness score: {c['recruiter_response_rate']:.2f}."
        )
            final_score = round(final_score * 1000) / 1000

            results.append({
                "candidate_id": c["id"],
                "score": float(final_score),
                "reasoning": reasoning
            })

        print("\nSorting Candidates...")

        results.sort(
        key=lambda x: (-x["score"], str(x["candidate_id"]))
        )

        return results