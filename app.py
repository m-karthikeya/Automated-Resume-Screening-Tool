#app

import streamlit as st
import pandas as pd
from src.extractor import get_text
from src.processor import calculate_similarity, analyze_skills, get_score_interpretation

st.set_page_config(page_title="Automated Resume Screener", layout="wide")

def main():
    st.title("Automated Resume Screening Tool")
    
    # Input Area
    with st.container(border=True):
        jd_input = st.text_area("Job Description Requirements:", placeholder="Paste JD here...", height=150)
        uploaded_files = st.file_uploader("Upload Resumes (PDF/DOCX):", type=["pdf", "docx"], accept_multiple_files=True)
        submit = st.button("Start Automated Screening", use_container_width=True)

    if submit:
        if not jd_input or not uploaded_files:
            st.error("Missing input data.")
            return

        results = []
        for file in uploaded_files:
            text = get_text(file)
            if text:
                score = round(calculate_similarity(jd_input, text) * 100, 2)
                matched, missing = analyze_skills(jd_input, text)
                
                results.append({
                    "Resume Name": file.name,
                    "Score": score,
                    "Status": get_score_interpretation(score),
                    "Found": matched if matched else "None",
                    "Missing": missing if missing else "None"
                })

        if results:
            df = pd.DataFrame(results).sort_values("Score", ascending=False)
            df.insert(0, "Priority", range(1, len(df) + 1))

            # --- PORTFOLIO SHOWCASE: Executive Metrics ---
            st.divider()
            m1, m2, m3 = st.columns(3)
            
            # Metric 1: Total uploaded
            m1.metric("Total Resumes", len(uploaded_files))
            
            # Metric 2: Highest score found
            highest_score = df['Score'].max()
            m2.metric("Highest Match", f"{highest_score}%")
            
            # Metric 3: FIXED - Now looks for 30% to match the "High: Strong Match" logic
            qualified_count = len(df[df['Score'] >= 30])
            m3.metric("Qualified Candidates", qualified_count)

            # --- RESULT TABLE ---
            st.subheader("Screening Results & Gap Analysis")
            # We drop the raw Score column to keep the table clean for HR users
            st.dataframe(df.drop(columns=["Score"]), hide_index=True, width="stretch")
            
            st.info("💡 'Missing' column identifies specific gaps in candidate suitability.")

if __name__ == "__main__":
    main()