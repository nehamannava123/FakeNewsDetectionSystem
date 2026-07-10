from flask import Flask, render_template, request
import requests
import re

app = Flask(__name__)

API_KEY = ""


def extract_keywords(text):
    words = re.findall(r'\b[A-Za-z]{4,}\b', text)

    stopwords = {
        "that", "this", "with", "from", "have", "were",
        "their", "they", "been", "into", "about", "after",
        "before", "which", "would", "there", "where",
        "said", "says", "also", "will", "them", "than"
    }

    keywords = []

    for word in words:
        word = word.lower()

        if word not in stopwords:
            keywords.append(word)

    keywords = list(dict.fromkeys(keywords))

    return " ".join(keywords[:10])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    news = request.form["news"]

    query = extract_keywords(news)

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={query}"
        f"&language=en"
        f"&pageSize=10"
        f"&apiKey={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    articles = data.get("articles", [])

    count = len(articles)

    if count >= 5:
        result = "VERIFIED"
        color = "#16a34a"

    elif count >= 2:
        result = "LIKELY VERIFIED"
        color = "#f59e0b"

    else:
        result = "UNABLE TO VERIFY"
        color = "#dc2626"

    return render_template(
        "index.html",
        result=result,
        color=color,
        count=count,
        query=query,
        articles=articles
    )


if __name__ == "__main__":
    app.run(debug=True)