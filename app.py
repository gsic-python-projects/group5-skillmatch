import streamlit as st
from cv_reader import read_cv, find_skills
from loader import load_job, load_applicants, clean_skills
from matcher import rank, matched_and_missing

st.set_page_config(page_title="SkillMatch", page_icon="🎯", layout="wide")
st.title("🎯 SkillMatch")
st.write("Who matches this job, and what is each person missing?")

job = load_job("data/job.txt")
job["title"] = st.sidebar.text_input("Job title", job["title"])
job["required"] = clean_skills(st.sidebar.text_input("Required skills", ", ".join(job["required"])))
job["nice"] = clean_skills(st.sidebar.text_input("Nice to have", ", ".join(job["nice"])))

files = st.sidebar.file_uploader("Upload CVs, one file per person",
                                 type=["pdf", "docx", "txt"], accept_multiple_files=True)
if files:
    applicants = []
    for number, file in enumerate(files):
        text = read_cv(file)
        if text.strip() == "":
            st.warning(f"Could not read text from {file.name}. Scanned or photographed CVs do not work.")
            continue
        label = file.name.rsplit(".", 1)[0]
        if label in [a["name"] for a in applicants]:
            label = f"{label} ({number + 1})"
        skills = find_skills(text, job["required"] + job["nice"])
        applicants.append({"name": label, "skills": skills, "years": 0})
else:
    st.sidebar.caption("Showing the sample applicants.")
    applicants = load_applicants("data/applicants.txt")

st.subheader(f"Ranking for {job['title']}")
st.dataframe([{"Name": name, "Score": score} if files else {"Name": name, "Score": score, "Years": years}
              for score, years, name in rank(applicants, job)])
st.caption("Keyword matching is a first look only. A person should make the decision.")

if applicants:
    st.subheader("Skill gap")
    name = st.selectbox("Applicant", [a["name"] for a in applicants])
    person = [a for a in applicants if a["name"] == name][0]
    for key, label in [("required", "Required skills"), ("nice", "Nice to have")]:
        matched, missing = matched_and_missing(person["skills"], job[key])
        st.write(f"**{label}**")
        st.success("Has: " + (", ".join(matched) or "none"))
        st.info("To learn: " + (", ".join(missing) or "nothing"))
