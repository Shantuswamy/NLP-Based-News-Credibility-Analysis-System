from fastapi import FastAPI
from model.unpickle import predict,model,model_version , RecommendedNews
from typing import Annotated 
from fastapi.responses import JSONResponse
from schema.data_validation import NewInput 


import time 
from loguru import logger



app=FastAPI(title='FastAPI',debug=True)






@app.get("/Home")
def home_page():
    return " hi iam here "

@app.get("/model_health")
def modelHealth():
    return { 
        'status code':200,
        'message':'ok',
        'version':model_version
    }

logger.add("logs/api.log", rotation="500 MB", retention="10 days", level="INFO")

@app.post("/Predict")
def PredictNews(input_obj :NewInput):
    input_text=input_obj.text
    
    try:
        start=time.time()
        predictions=predict(input_text)
        latency=time.time()-start
        logger.info(f"PREDICTION_SUCCESS | Text_Snippet: {input_text[:50]} | Result: {predictions} | Latency: {latency:.4f}s")

        return {
            "message":predictions,
            "latency":latency
        } 
    except Exception as e:
        logger.exception("Prediction_failed")
        return JSONResponse(status_code=500 , content={"modle Error":str(e)})


@app.post("/recommend")
def ShowReqNews(query,size : int ,countryname :str|None = None ,lang :str|None =None):
    news=RecommendedNews(query,size ,countryname,lang)
    articles = news.get("results", []) 

    filtered_news = [
        {
            "Title": article.get("title"),
            "Description": article.get("description"),
            "Author": article.get("creator"),
            "Published On": article.get("pubDate"),
            "Article link": article.get("link")
        }
        for article in articles[:size]
    ]

    return {"count": len(filtered_news), "data": filtered_news}