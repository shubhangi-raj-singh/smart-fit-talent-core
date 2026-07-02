# Smart-Fit-Talent-Core

## 🚀 Problem Statement
Traditional keyword-based hiring systems fail to identify true candidate-job fit. This project builds an AI-powered ranking engine that understands semantic relevance, career trajectory, and behavioral signals.

---

## 🧠 Solution Overview

We built a **hybrid AI ranking system** that combines:

- Sentence Transformer embeddings (semantic understanding)
- Feature engineering from structured candidate data
- Behavioral signal scoring
- Rule-based pre-filtering for efficiency

---

## 🏗️ Architecture

1. Load JD (job_description.docx)
2. Load 100K candidate dataset
3. Extract structured features (preprocess.py)
4. Pre-filter irrelevant candidates (speed optimization)
5. Generate embeddings using SentenceTransformer
6. Compute semantic similarity
7. Combine with:
   - Experience score
   - Skills match
   - Behavioral signals
8. Rank candidates
9. Export Top 100 CSV

---

## ⚙️ Technical Approach

### 1. Semantic Matching
- Model: `paraphrase-MiniLM-L3-v2`
- Converts JD + candidate profile into embeddings
- Uses cosine similarity for relevance

### 2. Feature Engineering
- Experience (years)
- Skills overlap
- Career history text
- Education background

### 3. Behavioral Signals
- GitHub activity
- Recruiter response rate
- Interview completion rate
- Offer acceptance rate

---

## ⚡ Optimizations

- Pre-filtering reduces dataset size before AI ranking
- Batch encoding for embeddings
- Lightweight transformer model for CPU efficiency
- Reduced sequence length for faster inference

---

## 📊 Output

- Final output: `team_individual.csv`
- Contains:
  - candidate_id
  - rank
  - score
  - reasoning

---

## 🏁 Result

The system produces a **ranked shortlist of top 100 candidates** based on:
- Skill relevance
- Experience alignment
- Behavioral signals
- Semantic understanding

---

## 🛠 Tech Stack

- Python
- PyTorch
- SentenceTransformers
- NumPy
- JSONL processing

---

## 👨‍💻 Author Notes

This system is designed for production-like ranking scenarios where:
- keyword matching is insufficient
- behavioral signals matter
- ranking quality > simple filtering

---