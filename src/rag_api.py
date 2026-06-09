"""

fastapi
cd src
uvicorn rag_api:app --reload

"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from search import getResults, RagResponse
from llm import llm_explain

 
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

class RequestText(BaseModel):
    prompt:str

class ResponseText(BaseModel):
    prompt:str
    chunks:list[str]


app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware( 
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def get_health()->str:
    return "API is running"


@app.post("/getchunks")
def query(request: RequestText)-> ResponseText:
    try:
        result = getResults(request.prompt)
        return ResponseText(
            prompt=request.prompt,
            chunks=result.retrieved_chunks
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    

"""
prompt
What are my rights as consumer
"""

@app.post("/explain")
def explain(request: RequestText)-> str:
    try:
        result = getResults(request.prompt).retrieved_chunks
        text = " ".join(result)
        response = llm_explain(text)
        return response.text
      
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))  