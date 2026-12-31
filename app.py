import streamlit as st
from pypdf import PdfReader

from ranker import rank

st.title("Resume Screener")
job = st.text_area("Job description", height=200)
files = st.file_uploader("Resumes (PDF or TXT)", type=["pdf", "txt"], accept_multiple_files=True)

if st.button("Rank resumes"):
    if not job.strip() or not files:
        st.warning("Add a job description and at least one resume.")
    else:
        names, texts = [], []
        for f in files:
            try:
                if f.name.lower().endswith(".pdf"):
                    text = " ".join(p.extract_text() or "" for p in PdfReader(f).pages)
                else:
                    text = f.getvalue().decode("utf-8", errors="ignore")
            except Exception:
                text = ""
            if text.strip():
                names.append(f.name)
                texts.append(text)
            else:
                st.warning(f"No readable text in {f.name}")
        if texts:
            st.table([{"Resume": n, "Match %": s} for n, s in rank(job, names, texts)])
