from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {"q": "مين أكتر واحدة بتعمل تيك توك؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 2},
    {"q": "مين أكتر واحدة بتحب تتصور؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 0},
    {"q": "مين أكتر واحدة بتقول أنا جاية في الطريق وبتيجي بعد ساعتين؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 0},
    {"q": "مين أكتر واحدة بتطلب أوردرات؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 2},
    {"q": "مين أكتر واحدة مش بتحضر المحاضرات؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 1},
    {"q": "مين أكتر واحدة بتنام في المحاضرة؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 3},
    {"q": "مين اللي هتتجوز أول واحدة في الشلة؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 1},
    {"q": "مين أكتر واحدة بتقول هذاكر بكرا ومبتذاكرش؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 1},
    {"q": "مين أكتر واحدة بتعيط من أي فيلم حزين؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 3},
    {"q": "مين أكتر واحدة بتخلص الباقة قبل نص الشهر؟", "options": ["مادونا", "منار", "آية", "أغابي"], "answer": 1},
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        score = 0
        for i, q in enumerate(questions):
            ans = request.form.get(f"q{i}")
            if ans is not None and int(ans) == q["answer"]:
                score += 1
        if score >= 8:
            msg = "انتي حافظة الشلة صم! انتي الـ Best Friend الحقيقية 😍🎉"
        elif score >= 5:
            msg = "عارفة نص الشلة، والنص التاني محتاج قعدة قهوة 😂☕"
        else:
            msg = "انتي أكيد لسه جديدة في الشلة! 😂😂"
        return render_template("result.html", score=score, total=len(questions), msg=msg)
    return render_template("index.html", questions=questions)

if __name__ == "__main__":
    app.run(debug=True)
