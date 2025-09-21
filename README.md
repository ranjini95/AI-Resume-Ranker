
**AI Resume Ranker** is a web-based application that helps recruiters and hiring managers automatically evaluate and rank resumes against a job description. Using Natural Language Processing (NLP) and sentence embeddings, the app calculates how well each resume matches the job requirements and provides a clear ranking.

## Features
- Paste a Job Description (JD) and upload multiple resumes (PDF/DOCX).  
- AI-powered ranking of resumes with a **match score (%)**.  
- Interactive table and bar chart visualization of results.  
- Preview the first part of each resume directly in the app.  
- Download ranked results as a CSV file.  
- Modern, professional interface built with **Streamlit**.  

## Technologies Used
- **Python**  
- **Streamlit** – Web interface  
- **Pandas** – Data handling  
- **NLP Libraries**: `nltk`, `sentence-transformers`, `scikit-learn`  
- **Resume Parsing**: `pdfplumber`, `python-docx`  

## How to Run Locally
1. Clone the repository:
```bash
git clone https://github.com/yourusername/AI-Resume-Ranker.git
cd AI-Resume-Ranker
