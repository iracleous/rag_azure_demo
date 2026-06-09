"""

fastapi
cd src
uvicorn rag_api:app --reload

"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from search import getResults, RagResponse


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

@app.post("/query")
def query(request: RequestText)-> ResponseText:
    try:
        result = getResults(request.prompt)
        return ResponseText(
            prompt=request.prompt,
            chunks=result.retrieved_chunks
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    


