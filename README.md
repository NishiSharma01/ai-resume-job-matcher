# AI Resume Skills Extractor & Job Match Score

## Overview
An end-to-end AI/ML project that analyzes resumes against job descriptions and
provides an explainable job match score.

## Users
- Early job applicants
- Recruiters for initial screening

## Key Features
- Resume parsing
- NLP-based skill extraction
- Semantic job matching
- Explainable scoring

## Tech Stack
- Python
- NLP (spaCy, NLTK)
- Sentence Transformers
- FastAPI

## Semantic Matching
Semantic similarity is computed using Sentence-BERT embeddings
and cosine similarity to handle skill synonyms and contextual matches.

## Job Match Scoring
The final match score is computed using a weighted hybrid approach that
combines skill overlap and semantic similarity. Each component score is
returned separately to ensure explainability and fairness.

Note: Skill matching is performed using a canonical skill taxonomy to ensure
consistent and explainable evaluation. Semantic similarity is computed on the
full resume and job description text to capture contextual alignment.

