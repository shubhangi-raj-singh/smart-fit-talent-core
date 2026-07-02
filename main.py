import os
import csv

from utils import read_docx, load_jsonl
from preprocess import extract_candidate_features
from ranker import HybridRanker


def main():
    print("=" * 60)
    print(" Intelligent Candidate Discovery & Ranking ")
    print("=" * 60)

    jd_path = "job_description.docx"
    data_path = os.path.join("data", "candidates.jsonl")
    output_path = "team_individual.csv"

    if not os.path.exists(jd_path):
        print("Job Description not found.")
        return

    if not os.path.exists(data_path):
        print("Candidate dataset not found.")
        return

    print("\nLoading Job Description...")
    jd_text = read_docx(jd_path)

    print("Loading Candidate Dataset...")
    raw_dataset = load_jsonl(data_path)

    print(f"Loaded {len(raw_dataset)} candidates.\n")

    print("Extracting Candidate Features...")

    processed_features = []

    for candidate in raw_dataset:
        processed_features.append(
            extract_candidate_features(candidate)
        )

    print(f"Feature extraction completed for {len(processed_features)} candidates.")

    # ==========================
    # FAST PRE-FILTER
    # ==========================

    print("\nApplying Intelligent Pre-Filter...")

    ai_titles = [
        "ai",
        "ml",
        "machine learning",
        "data scientist",
        "data science",
        "engineer",
        "software",
        "backend",
        "nlp",
        "search",
        "retrieval",
        "ranking",
        "recommendation"
    ]

    filtered = []

    for c in processed_features:

        title = (
            c["title"] + " " +
            c["headline"]
        ).lower()

        if (
            c["exp"] >= 4
            and any(word in title for word in ai_titles)
        ):
            filtered.append(c)

    print(f"Candidates after filter : {len(filtered)}")

    # Agar filter bahut strict ho gaya ho
    if len(filtered) < 5000:
        filtered = processed_features

    print("\nRunning AI Ranking...\n")

    ranker = HybridRanker()

    ranked = ranker.calculate_scores(
        filtered,
        jd_text
    )

    ranked = ranked[:100]

    print("Writing Submission File...")

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "candidate_id",
                "rank",
                "score",
                "reasoning"
            ]
        )

        writer.writeheader()

        for i, row in enumerate(ranked, start=1):

            writer.writerow({

                "candidate_id": row["candidate_id"],

                "rank": i,

                "score": f"{row['score']:.4f}",

                "reasoning": row["reasoning"]

            })

    print("\nDone.")
    print(f"Submission saved -> {output_path}")


if __name__ == "__main__":
    main()