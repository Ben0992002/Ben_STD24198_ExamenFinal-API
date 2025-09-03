from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import Response, JSONResponse

# Créons une instance de l'application FastAPI.
app = FastAPI()

# Le modèle Pydantic correspond au schéma Objet du fichier YAML.
class Student(BaseModel):
    reference: str
    first_name: str
    last_name: str
    age: int

# Une liste pour stocker nos objets.
students_store: List[objet] = []

@app.get('/ping')
def ping():
    return Response(content="pong", status_code=200, media_type="text/plain")

@app.get('/welcome')
def welcome(name: str):
    return Response(content=f"Welcome {name}!", status_code=200, media_type="text/plain")

@app.get('/objets')
def get_students():
    return JSONResponse(content=[], status_code=200, media_type="application/json")

@app.post('/objets')
def create_students(students_payload: List[objet]):
    global students_store # Permet de modifier la liste students_store
    students_store.extend(students_payload)
    return JSONResponse(content=students_store, status_code=201, media_type="application/json")