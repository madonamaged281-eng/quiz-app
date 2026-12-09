from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {"q": "مين أكتر واحدة بتعمل تيك توك؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "آية"},
    {"q": "مين أكتر واحدة بتحب تتصور؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "مادونا"},
    {"q": "مين أكتر واحدة بتقول أنا جاية في الطريق وبتيجي بعد ساعتين؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "مادونا"},
    {"q": "مين أكتر واحدة بتطلب أوردرات؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "آية"},
    {"q": "مين أكتر واحدة مش بتحضر المحاضرات؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "منار"},
    {"q": "مين أكتر واحدة بتنام في المحاضرة؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "أغابي"},
    {"q": "مين اللي هتتجوز أول واحدة في الشلة؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "منار"},
    {"q": "مين بتخلص فلوسها أول الشهر؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "منار"},
    {"q": "مين بتضحك الشلة كلها؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "أغابي"},
    {"q": "مين بتقول هتذاكر بكرا ومبتذاكرش؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": "منار"},
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        score = 0
        results = []
        for i, q in enumerate(questions):
            ans = request.form.get(f"q{i}")
            chosen = q["options"][int(ans)] if ans is not None else ""
            if chosen == q["answer"]:
                score += 1
                results.append({"q": q["q"], "correct": q["answer"], "ok": True})
            else:
                results.append({"q": q["q"], "correct": q["answer"], "ok": False})
        if score >= 8:
            msg = "انتي حافظة الشلة صم! انتي الـ Best Friend الحقيقية 😍🎉"
        elif score >= 5:
            msg = "عارفة نص الشلة، والنص التاني محتاج قعدة قهوة 😂☕"
        else:
            msg = "انتي أكيد لسه جديدة في الشلة! 😂😂"
        return render_template("result.html", score=score, total=len(questions), msg=msg, results=results)
    return render_template("index.html", questions=questions)

if __name__ == "__main__":
    app.run(debug=True)
