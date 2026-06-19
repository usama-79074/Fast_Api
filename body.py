from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Person(BaseModel):
    id:int
    name:str
    email:str


@app.post("/person/")
def create_person(person: Person):
    return {
        "message": "Person created",
        "data": person,
        "Adress":"kps road Raheem Town Ferozwla District Shiekhupura"
    }


#PYDANTIC LIBARARY USE FOR DATA VALIDATION


