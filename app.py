from flask import Flask, render_template, request

app = Flask(__name__)

QUESTIONS = [
    {"q": "مين فينا بينام أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بياكل أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بيعصب أسرع؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بيضحك أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا رومانسي أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا كسول أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بيصرف أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بيحب الخروج أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا عنيد أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
    {"q": "مين فينا بيحب التاني أكتر؟", "options": ["أنا", "هو / هي", "احنا الاتنين", "ولا واحد"]},
]

@app.route("/")
def index():
    return render_template("index.html", questions=QUESTIONS)

@app.route("/result", methods=["POST"])
def result():
    answers = []
    for i in range(len(QUESTIONS)):
        answers.append(request.form.get(f"q{i}", ""))
    try:
        return render_template("result.html", questions=QUESTIONS, answers=answers)
    except Exception:
        return "<h1 style='text-align:center; font-family:Arial'>خلص اللعب! 😂❤️</h1><p style='text-align:center'><a href='/'>العب تاني</a></p>"

if __name__ == "__main__":
    app.run(debug=True)
