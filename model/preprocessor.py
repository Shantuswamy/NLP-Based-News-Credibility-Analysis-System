import spacy
import string


punc=set(string.punctuation)
def remove_spl_chars(data):
    fresh=''
    for i in data:
        if i not in punc:
            fresh=fresh + i
    return fresh

nlp=spacy.load("en_core_web_sm")

def spcy_lemmatizer(data):
    doc=nlp(data)
    filter=[token.lemma_ for token in doc if not token.is_stop and not token.is_punct and not token.is_space]
    return " ".join(filter)



def to_dense(x):
    return x.toarray()



