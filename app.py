from flask import Flask, render_template, request
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import heapq

import nltk

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

app = Flask(__name__)

def summarize_text(text):
    sentances = sent_tokenize(text)
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))

    word_fre = {}

    for word in words:
        if word.isalnum() and word not in stop_words:
            if word not in word_fre:
                word_fre[word] = 1
            else:
                word_fre[word] += 1

    sentence_scores = {}

    for sentence in sentances:
        for word in word_tokenize(sentence.lower()):
            if word in word_fre:
                if sentence not in sentence_scores:
                    sentence_scores[sentence] = word_fre[word]
                else:
                    sentence_scores[sentence] += word_fre[word]

    best_sentences = heapq.nlargest(2, sentence_scores, key=sentence_scores.get)
    summary = " ".join(best_sentences)

    return summary

@app.route('/', methods=['GET', 'POST'])
def index():
    summary = ""
    if request.method == 'POST':
        user_text = request.form['text']
        summary = summarize_text(user_text)

    return render_template('index.html', summary=summary)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)