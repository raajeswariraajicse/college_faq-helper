from flask import Flask, render_template, request

app = Flask(__name__)

faq = {
    "library": "The college library is located in the main academic block.",
    "library timings": "The library is open from 9 AM to 5 PM.",
    "exam": "Semester examination dates will be announced by the college.",
    "attendance": "Students should maintain at least 75% attendance.",
    "bus pass": "Students can apply for a bus pass at the college office.",
    "hostel": "The college hostel is available for students.",
    "certificate": "Contact the college office to apply for a bonafide certificate.",
    "principal": "Please contact the college office for principal details.",
    "office timings": "The college office is open from 9 AM to 5 PM.",
    "front office": "Contact the front office for college enquiries."
}


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "").lower().strip()

        for key, answer in faq.items():
            if key in question:
                result = {
                    "answer": answer,
                    "source": key,
                    "mode": "faq"
                }
                break

        if result is None:
            result = {
                "answer": "Sorry, I don't know the answer. Please contact the college office.",
                "source": "",
                "mode": "unknown"
            }

    return render_template(
        "index.html",
        question=question,
        result=result
    )


@app.route("/about")
def about():
    return "<h1>College FAQ Helper</h1><p>Built by Karthika.</p>"


@app.route("/Contact")
def Contact():
    return "<h1>Front Office</h1><p>Receptionist: Narthana</p>"


if __name__ == "__main__":
    app.run(debug=True)