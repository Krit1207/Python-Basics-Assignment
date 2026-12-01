# Q11: Parse job postings and count matching skills.
postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    " web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL",
]

my_skills = {"python", "sql", "html"}
jobs = []

for posting in postings:
    title, city, salary, skills_text = posting.split("|")

    job = {
        "title": title.strip().title().replace("Ml ", "ML "),
        "city": city.strip().title(),
        "salary": int(salary.strip()),
        "skills": [skill.strip().lower() for skill in skills_text.split(",")],
    }
    jobs.append(job)

python_jobs = []
highest_salary_job = jobs[0]

for job in jobs:
    matching_skills = 0
    for skill in job["skills"]:
        if skill in my_skills:
            matching_skills += 1

    print(
        f"{job['title']:<16} {job['city']:<9} "
        f"NPR {job['salary']:,} match {matching_skills}/{len(job['skills'])}"
    )

    if "python" in job["skills"]:
        python_jobs.append(job["title"])

    if job["salary"] > highest_salary_job["salary"]:
        highest_salary_job = job

first_title = jobs[0]["title"].upper()
letter_count = len(first_title.replace(" ", ""))

print(f"Jobs needing Python: {python_jobs}")
print(f"Highest salary: {highest_salary_job['title']}")
print(f"Title in capitals: {first_title} | letters: {letter_count}")