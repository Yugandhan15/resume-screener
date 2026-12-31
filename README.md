# Resume Screener

Ranks resumes by how closely their wording matches a job description.

## Features
- Upload several PDF or TXT resumes
- Ranked table with match percentages
- Warns about unreadable files

## How it works
1. Text is taken from each resume.
2. TF-IDF turns it and the job description into numbers.
3. Cosine similarity ranks the resumes.

## Getting started
```
pip install -r requirements.txt
streamlit run app.py
```

## Tech stack
Python, Streamlit, scikit-learn, pypdf

## Project structure
```
app.py      User interface
ranker.py   Ranking logic
```

## Limitations
- Matches words, not meaning
- Not suitable as the only basis for hiring
