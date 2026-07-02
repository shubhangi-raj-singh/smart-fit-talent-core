def clean_text(text):
    if text is None:
        return ""
    return str(text).strip()


def extract_candidate_features(candidate):

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})

    # --------------------------
    # Basic Profile
    # --------------------------

    candidate_id = candidate.get("candidate_id", "UNKNOWN")

    title = clean_text(profile.get("current_title", ""))

    headline = clean_text(profile.get("headline", ""))

    summary = clean_text(profile.get("summary", ""))

    exp = float(
        profile.get(
            "years_of_experience",
            0
        )
    )

    # --------------------------
    # Skills
    # --------------------------

    skills = []

    for skill in candidate.get("skills", []):

        if isinstance(skill, dict):

            name = clean_text(
                skill.get("name", "")
            )

            if name:
                skills.append(name)

        elif isinstance(skill, str):

            skills.append(
                clean_text(skill)
            )

    # AI Core Skills
    ai_keywords = {
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "llm",
        "rag",
        "nlp",
        "bert",
        "transformer",
        "vector",
        "embedding",
        "retrieval",
        "ranking",
        "recommendation",
        "faiss",
        "pinecone",
        "weaviate",
        "milvus",
        "elasticsearch",
        "opensearch",
        "langchain",
        "huggingface",
        "sentence-transformers"
    }

    matched = 0

    for skill in skills:

        s = skill.lower()

        if any(keyword in s for keyword in ai_keywords):

            matched += 1

    # --------------------------
    # Career History
    # --------------------------

    history = []

    for job in candidate.get("career_history", []):

        title_job = clean_text(
            job.get("title", "")
        )

        company = clean_text(
            job.get("company", "")
        )

        desc = clean_text(
            job.get("description", "")
        )

        history.append(
            f"{title_job} {company} {desc}"
        )

    career_history_text = " ".join(history)

    # --------------------------
    # Education
    # --------------------------

    education = []

    for edu in candidate.get("education", []):

        degree = clean_text(
            edu.get("degree", "")
        )

        field = clean_text(
            edu.get(
                "field_of_study",
                ""
            )
        )

        education.append(
            degree + " " + field
        )

    education_text = " ".join(education)

    # --------------------------
    # Assessment Average
    # --------------------------

    assessment = signals.get(
        "skill_assessment_scores",
        {}
    )

    values = []

    if isinstance(assessment, dict):

        for value in assessment.values():

            try:

                values.append(float(value))

            except:

                pass

    assessment_avg = (
        sum(values) / len(values)
        if values else 0
    )

    # --------------------------
    # Output
    # --------------------------

    return {

        "id": candidate_id,

        "title": title,

        "headline": headline,

        "summary": summary,

        "exp": exp,

        "skills": skills,

        "matched_skills_count": matched,

        "career_history_text": career_history_text,

        "education_text": education_text,

        "profile_completeness":
            signals.get(
                "profile_completeness_score",
                0
            ) / 100,

        "github_score":
            max(
                0,
                signals.get(
                    "github_activity_score",
                    0
                )
            ),

        "assessment_avg":
            assessment_avg,

        "recruiter_response_rate":
            signals.get(
                "recruiter_response_rate",
                0
            ),

        "interview_completion_rate":
            signals.get(
                "interview_completion_rate",
                0
            ),

        "offer_acceptance_rate":
            max(
                0,
                signals.get(
                    "offer_acceptance_rate",
                    0
                )
            ),

        "open_to_work":
            signals.get(
                "open_to_work_flag",
                False
            )
    }