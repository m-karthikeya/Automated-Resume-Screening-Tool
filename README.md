
# 🔍 Automated Resume Screening Tool

![Project Demo](images/Animation.gif)

## Project Overview
Screening is the process of evaluating, testing, or examining people to determine their suitability and status. This tool automates the most time-consuming part of recruitment: identifying which candidates meet the core requirements and which have significant skill gaps.

Using Natural Language Processing (NLP), this application transforms unstructured resume text into mathematical vectors to calculate a Relevance Score against a Job Description. It acts as an intelligent filter, allowing HR professionals to focus on the highest-priority talent immediately.

---

## Key Features
- Suitability Assessment: Categorizes candidates into High: Strong Match, Medium, or Low based on calibrated NLP similarity.
- Gap Analysis: A Found vs. Missing skill engine that tells you exactly why a candidate is or isn't a fit.
- Executive Metrics: High-level dashboard stats showing total resumes, top match percentages, and qualified candidate counts.
- Priority Ranking: Automatically sorts the candidate pool so the best fits appear at the top.
- Multi-Format Support: Ingests and processes both PDF and DOCX files seamlessly.

---

## Technical Architecture
The tool uses a modular Information Retrieval pipeline to ensure accuracy without the overhead of heavy AI models:

![Technical Architecture](images/project_architecture.png)

### The Logic Under the Hood
1. Text Preprocessing: Raw text is cleaned using Regex to remove noise like URLs, special characters, and extra whitespace.
2. TF-IDF Vectorization: Converts text into a matrix of TF-IDF features. This weighs the importance of specific technical terms like Python or AWS over common words.
3. Cosine Similarity: Measures the cosine of the angle between the Job Description vector ($A$) and the Resume vector ($B$):
   $$\text{similarity} = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$
4. Suitability & Gap Analysis: The engine performs a set-overlap check to identify specific technical keywords found in the JD but missing in the resume.

---

## Project Structure
```text
Automated-Resume-Screening-Tool/
│
├── data/
│   └── resumes/            # Directory for candidate files (.gitkeep)
│
├── images/
│   ├── Animation.gif       # UI/UX Demo for showcase
│   └── project_architecture.png # Technical Logic Diagram (Matplotlib)
│
├── src/
│   ├── __init__.py
│   ├── extractor.py        # Logic for PDF/DOCX text extraction
│   └── processor.py        # NLP Engine, Suitability & Gap Analysis
│
├── .gitignore              # Prevents uploading venv and junk files
├── app.py                  # Main Streamlit Dashboard
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation

```

---

## Tech Stack

* Language: Python 3.13
* NLP: Scikit-learn (TF-IDF, Cosine Similarity)
* Frontend: Streamlit
* Data Handling: Pandas, NumPy
* Document Parsing: PyPDF2, python-docx
* Visualization: Matplotlib (Architecture Diagram)

---

## Installation & Usage

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/Automated-Resume-Screener.git](https://github.com/YOUR_USERNAME/Automated-Resume-Screener.git)
cd Automated-Resume-Screener

```

### 2. Set up Virtual Environment

```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Run the Application

```bash
streamlit run app.py

```

---

## Sample Output Simulation

When screening against a Python Developer role requiring SQL, AWS, and Pandas:

| Priority | Resume Name | Score | Status | Found | Missing |
| --- | --- | --- | --- | --- | --- |
| 1 | Arjun_Mehta_Python_Dev.docx | 34.4% | High: Strong Match | Python, Sql, Aws, Pandas, Agile, Git, Api, Rest | None |
| 2 | Sarah_Jenkins_Software_Eng.docx | 18.2% | Medium: Potential Match | Python, Sql, Git | Aws, Pandas, Agile, Api, Rest |
| 3 | Michael_Chen_Marketing.pdf | 2.1% | Low: Not Relevant | Git | Python, Sql, Aws, Pandas, Agile, Api, Rest |

---

## Learning Outcomes

* Vector Space Modeling: Mastered the implementation of TF-IDF for document comparison.
* Calibrated Scoring: Learned that mathematical similarity in NLP requires threshold calibration to match real-world High Suitability.
* Executive UI Design: Designed a dashboard that focuses on decision-making metrics rather than raw technical data.
* Architecture as Code: Utilized Matplotlib to programmatically generate system documentation for professional showcase.

---

Developed by Miththanthaya Karthikeya

```

```