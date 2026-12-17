from nltk.stem import SnowballStemmer
import spacy


def english(text):
    nlp = spacy.load("en_core_web_sm")
    stem = SnowballStemmer("english")
    return [
        (x.text, stem.stem(x.text), x.lemma_)
        for x in nlp(text)
        if x.is_alpha and not x.is_stop
    ]


def turkish(text):
    nlp = spacy.blank("tr")
    return [x.text for x in nlp(text) if x.is_alpha and not x.is_stop]
