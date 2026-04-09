import numpy as np
import pandas as pd
import joblib ,time , sys , __main__
from model.preprocessor import spcy_lemmatizer ,to_dense
from newsdataapi import NewsDataApiClient


sys.modules['__main__'].spcy_lemmatizer = spcy_lemmatizer
sys.modules['__main__'].to_dense = to_dense


api=NewsDataApiClient(apikey="pub_2eef2745d9f1408389808f685e3f7dcf")

model=joblib.load(r"model\Gnb_val62_88_model.pkl")

model_version='1.0.2'

def predict(newtext :dict):
    
    cleantext=str(newtext)
    prob = model.predict_proba([cleantext])[0] # Get probabilities for both classes
    
    confidence = max(prob) * 100
    label = "It is True News" if confidence > 50 else "It is a Fake News"
    return {"prediction": label, "confidence": f"{confidence:.2f}%"}


def RecommendedNews(query :str ,size :int|None ,countryname :str|None = None ,lang :str|None =None ): #):
    response=api.news_api(q=query,size=size,country=countryname , language=lang)
    return response