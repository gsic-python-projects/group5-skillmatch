# Shared menu. Already wired up. Change it together, through a pull request.
from loader import load_job, load_applicants
from matcher import rank
from report import show_ranking, show_gaps, save_shortlist

job = load_job("data/job.txt")
applicants = load_applicants("data/applicants.txt")

while True:
    print("\n=== SkillMatch ===")
    print("1. Rank applicants")
    print("2. Skill gap for one applicant")
    print("3. Save shortlist")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        show_ranking(rank(applicants, job))
    elif choice == "2":
        name = input("Applicant name: ").strip().lower()
        found = [a for a in applicants if a["name"].lower() == name]
        if found:
            show_gaps(found[0], job)
        else:
            print("Applicant not found.")
    elif choice == "3":
        save_shortlist("output/shortlist.txt", rank(applicants, job))
        print("Saved to output/shortlist.txt")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
