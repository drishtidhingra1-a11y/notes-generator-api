from fastapi import FastAPI 
from pydantic import BaseModel

from llm_client import generate_response
from prompts import generate_prompt

app=FastAPI()

class Notes(BaseModel):
    topic:str
    level:str
    length:str

@app.get("/")
def home():
    return {"message":"this is the notes generator api"}

@app.post("/notes")
def notes_generator(text:Notes):
    prompt=generate_prompt(
        topic=text.topic,
        level=text.level,
        length=text.length
    ) #to convert json to notes object
    Notes_text=generate_response(prompt)

    return{
        "notes":Notes_text 
    }