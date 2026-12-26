from flask import Flask, render_template, request

app = Flask(__name__)

VOWELS = set("aeiouAEIOU")


@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    vowel_count = None

    if request.method == "POST":
        text = request.form.get("text", "")
        vowel_count = sum(1 for ch in text if ch in VOWELS)

    return render_template("index.html", text=text, vowel_count=vowel_count)


if __name__ == "__main__":
    app.run(debug=True)