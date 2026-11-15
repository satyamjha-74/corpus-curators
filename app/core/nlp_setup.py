import nltk

REQUIRED = {
    "punkt_tab": "tokenizers/punkt_tab",
    "averaged_perceptron_tagger_eng": "taggers/averaged_perceptron_tagger_eng",
    "stopwords": "corpora/stopwords",
}


def ensure_nltk_data():
    """NLTK data missing ho to apne aap download kar leta hai."""
    for pkg, path in REQUIRED.items():
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(pkg, quiet=True)