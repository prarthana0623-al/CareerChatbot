from flask import Flask, render_template, request
import joblib
import os
from career_details import career_details

# base + template folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(BASE_DIR, "templates")

app = Flask(__name__, template_folder=template_dir)

# load trained model once
model = joblib.load("career_model.pkl")


def rule_based_career(interests_text: str):
    text = interests_text.lower()

    # networking
    if any(w in text for w in ["networking", "router", "switches", "ccna", "network engineer"]):
        return "Network Engineer / Network Administrator"

    # mbbs / doctor
    if any(w in text for w in ["mbbs", "doctor", "neet", "hospital", "surgeon", "human anatomy"]):
        return "MBBS Doctor / Medical Professional"

    # ui/ux & design
    if any(w in text for w in ["ui", "ux", "user experience", "user interface", "figma", "wireframe"]):
        return "UI/UX Designer"

    # cybersecurity
    if any(w in text for w in ["cybersecurity", "ethical hacking", "penetration testing", "security analyst"]):
        return "Cybersecurity Analyst"

    # data-related (including machine learning)
    if any(w in text for w in ["machine learning", "ml", "deep learning",
                               "data analysis", "data analyst", "data mining",
                               "data science", "statistics"]):
        return "Data Analyst / Data Scientist"

    # software / programming (.NET, JS etc.)
    if any(w in text for w in [".net", "c#", "dot net", "asp.net", "javascript",
                               "java", "python", "programmer", "developer"]):
        return "Software Developer"

    # if no rule fired
    return None


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        education = request.form.get("education")
        interests = request.form.get("interests")

        # 1) Try rule-based override first
        rb_career = rule_based_career(interests)
        if rb_career is not None:
            predicted_career = rb_career
        else:
            # 2) Fall back to ML model
            predicted_career = model.predict([interests])[0]

        # always at least the predicted career
        careers = [predicted_career]

        # default generic values
        courses = [
            f"Bachelor / Master program related to {predicted_career}",
            f"Online certification in {predicted_career}",
        ]
        skills = [
            f"Tools and technologies used in {predicted_career}",
            "Problem solving and analytical thinking",
            "Communication and teamwork",
        ]

        # if we have detailed info for this career, override defaults
        if predicted_career in career_details:
            details = career_details[predicted_career]
            courses = details.get("courses", courses)
            skills = details.get("skills", skills)

        return render_template(
            "result.html",
            name=name,
            education=education,
            interests=interests,
            domain=predicted_career,
            careers=careers,
            courses=courses,
            skills=skills,
        )

    # GET request → just show the form
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
