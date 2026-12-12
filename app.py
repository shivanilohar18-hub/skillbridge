import os
from flask import Flask, render_template, request
from database import create_table, add_student, get_students

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

create_table()


skill_jobs = {
    "python": "Python Developer",
    "java": "Java Developer",
    "machine learning": "Machine Learning Engineer",
    "ml": "Machine Learning Engineer",
    "html": "Web Developer",
    "css": "Web Developer",
    "sql": "Database Administrator",
    "data science": "Data Scientist",
    "flask": "Python Flask Developer",
    "ai": "AI Engineer"
}


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    message_type = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        skills = request.form.get("skills", "").strip().lower()

        if not name or not skills:
            result = "Please enter both name and skills."
            message_type = "error"

        elif len(name) > 100 or len(skills) > 500:
            result = "Name or skills are too long."
            message_type = "error"

        else:
            added = add_student(name, skills)

            if not added:
                result = "This student is already registered."
                message_type = "error"

            else:
                jobs = []

                for skill, job in skill_jobs.items():
                    if skill in skills and job not in jobs:
                        jobs.append(job)

                if not jobs:
                    jobs.append("Software Developer")

                result = (
                    f"Hello {name}! Recommended Jobs: "
                    f"{', '.join(jobs)}"
                )

                message_type = "success"

    return render_template(
        "index.html",
        result=result,
        message_type=message_type
    )


@app.route("/dashboard")
def dashboard():

    students = get_students()
    total_students = len(students)

    return render_template(
        "dashboard.html",
        students=students,
        total_students=total_students
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug = True)